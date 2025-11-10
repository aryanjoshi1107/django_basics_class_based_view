from django.shortcuts import render,redirect
from django.contrib.auth.forms import AuthenticationForm , UserCreationForm
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# Create your views here.

def sign_up(request):
    
    if request.user.is_authenticated:
        return redirect('/')
    
    if request.method == 'POST':
       form = UserCreationForm(request.POST)
       if form.is_valid():
           user=form.save()
           login(request,user)
           messages.success(request, 'You have singed up successfully.')
           return redirect('/')
    else:
        inital_data={'username':'','password1':'','password2':''}
        form = UserCreationForm(initial=inital_data)
    return render(request, 'register.html', { 'form': form,'title':"Registration"})



def sign_in(request):
    if request.method == 'GET':
        form = AuthenticationForm()
        return render(request, 'login.html', {'form': form})
    
    elif request.method == "POST":
        form = AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('/')
    return render(request,'login.html',{'form': form})
    
@login_required
def sign_out(request):
    logout(request)
    messages.success(request,f'You have been logged out.')
    return redirect('login') 