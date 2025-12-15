from django.contrib import messages
from django.contrib.auth import authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.shortcuts import render, redirect
from django.http import HttpResponse,response,request
from .forms import ProfileForm
from .models import Profile


# Create your views here.
def home(request):
    return render(request,'registration/home.html')
def register(request):
    if not request.user.is_authenticated:
        if request.method == "POST":
            form = UserCreationForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect("student:login")
        else:
            form = UserCreationForm()

        return render(request, "registration/registration.html", {"form": form})
    else:
        messages.warning(request, " you already logged in ")
        return redirect("student:home")
@receiver(post_save,sender=User)
def create_user_profile(sender,instance,created,**kwargs):
    if created:
        Profile.objects.create(user=instance)
@receiver(post_save,sender=User)
def save_user_profile(sender,instance,**kwargs):
    instance.profile.save()

def profile(request):
    if request.user.is_authenticated:
        profile = request.user.profile
        instance = profile
        if request.method == "POST":
            form=ProfileForm(request.POST,instance=profile)
            if form.is_valid():
                form.save()
                return redirect("student:home")
        else:
            form=ProfileForm(instance=request.user)
            data=Profile.objects.get(user=request.user)
            return render(request, "registration/profile.html", {"form": form,'data':data})

    else:
        data=Profile.objects.all()
        messages.warning(request, " you need to be logged in first")
    return redirect( "student:login")
def details(request):
    if request.user.is_authenticated:
        data=User.objects.all()
        return render(request,'registration/details.html',{"data":data})
    else:
        messages.warning(request, " you need to be logged in first")
        return redirect("student:login")

def search(request):
    query = request.GET.get('search')
    if query:
        data=User.objects.filter(username__icontains=query)
    else:
        dat=[]
    return render(request,'registration/search.html',{"data":data})





