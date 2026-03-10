from django.shortcuts import render
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Profile
from django.contrib import messages

def welcome(request):
    return render(request, 'welcome.html')


def signup_view(request):
    if request.method == "POST":
        # Frontend se data uthaya (Easy Way)
        u_name = request.POST.get('username')
        u_email = request.POST.get('email')
        u_pass = request.POST.get('password')
        u_phone = request.POST.get('phone')
        u_dob = request.POST.get('dob')

        # 1. User banaya
        new_user = User.objects.create_user(username=u_name, email=u_email, password=u_pass)
        
        # 2. Extra info (Phone, DOB) Profile mein save ki
        Profile.objects.create(user=new_user, phone=u_phone, dob=u_dob)
        messages.success(request, 'Registered Successfully! Redirecting to login...')
        return render(request, 'signup.html', {'registered': True})

    return render(request, 'signup.html')


def login_view(request):
    if request.method == "POST":
        u_name = request.POST.get('username')
        u_pass = request.POST.get('password')
        
        # User ko database mein check karna
        user = authenticate(request, username=u_name, password=u_pass)
        
        if user is not None:
            login(request, user) # Session start
            return redirect('home') # 'home' aapke URL ka name hona chahiye
        else:
            messages.error(request, "Invalid Username or Password")
            return render(request, 'login.html', {'error': 'Invalid Credentials'})
            
    return render(request, 'login.html')
