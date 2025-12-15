from django.urls import path,include
from .views import home, profile
from django.contrib.auth import views as auth_views
from .views import register,details,search


app_name = 'student'
urlpatterns = [
    path('',home,name='home'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('register/', register, name='register'),
    path('profile/', profile, name='profile'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('details/',details,name='details'),
    path('search/', search, name='search'),



]