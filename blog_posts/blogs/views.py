from django.shortcuts import render,redirect
from django.template  import loader
from .models import Blog
from .forms import BlogForm
from django.views.generic.list import ListView
from django.views.generic.edit import CreateView
from django.contrib import messages
from django.urls import reverse_lazy
from django.http import HttpResponseServerError
from django.contrib.auth.decorators import login_required
from datetime import datetime


# Create your views here.


class AddBlog(CreateView):
    model = Blog
    context_object_name = "form"
    fields = ['title','content','is_published']
    success_url = reverse_lazy('BlogList')
    
    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, "The Blog was created successfully.")
        return super(AddBlog,self).form_valid(form)


class BlogList(ListView):
    model = Blog
    context_object_name = 'blogs'
    queryset = Blog.objects.filter(is_published = True)
     




@login_required
def update(request,id):
    # fetching blog instance  in order to use that in frontend  for updation
    blog= Blog.objects.get(id=id)
    if request.method == 'POST':
        form = BlogForm(request.POST)
        if form.is_valid():
            try:
                cleaned_data= form.cleaned_data
                blog.title = cleaned_data.get('title')
                blog.content = cleaned_data.get('content')
                blog.updatedAt = datetime.now()
                if cleaned_data.get('is_published'):
                    blog.is_published= cleaned_data.get('is_published')
                else:
                    blog.is_published = False
                
                blog.save()
                return redirect('/')
            except Blog.DoesNotExist:
                return render('notfound.html',status=404)
    else:
        form = BlogForm(instance=blog)
        return render(request, 'alterblog.html',{ 'form':form, 'title':'update Blog'})


@login_required
def delete(request, id):
    try:
        blog = Blog.objects.get(id=id)
        blog.delete()
        return redirect('/myblog')
    except Blog.DoesNotExist:
        return render(request,'notfound.html')
    except Exception as e:
        print(f"Error deleting blog {id}: {e}")
        return HttpResponseServerError("An unexpected error occurred.")


class OwnerBlogList(ListView):
    model = Blog
    context_object_name = 'blogs'  
    def get_queryset(self):
        return Blog.objects.filter(author=self.request.user)

    
