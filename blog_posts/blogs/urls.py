from django.urls import path
from . import views
from .views import BlogList,OwnerBlogList,AddBlog

urlpatterns = [
    path('', BlogList.as_view(template_name = "home.html"), name='BlogList'),
    # ṭhis myblog will return all the blogs of logged in user 
    path('myblog/',OwnerBlogList.as_view(template_name ="posted_blog.html"),name = 'OwnerBlogList'),
    path('add/', AddBlog.as_view(template_name='alterblog.html'), name='add_blog'),
    path('update/<int:id>/', views.update, name='update_blog'),
    path('delete/<int:id>/', views.delete, name='delete_blog'),
]