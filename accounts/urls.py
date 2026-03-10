from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.welcome, name='welcome'), # Welcome page
    path('signup/', views.signup_view, name='signup'), # Signup page ka rasta
    path('login/', views.login_view, name='login'),# Login page ka rasta
    path('logout/', auth_views.LogoutView.as_view(next_page='welcome'), name='logout'),
]