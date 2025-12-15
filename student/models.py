from django.contrib.auth.models import User
from django.db import models

# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=100,null=True,blank=True,default='')
    email = models.EmailField(max_length=100,null=True,blank=True,default='')
    age = models.IntegerField(null=True,blank=True,default=0)
    Class=models.IntegerField(null=True,blank=True,default=0)
    address = models.CharField(max_length=100,null=True,blank=True,default='')
    phone = models.IntegerField(null=True,blank=True,default=0)
    email = models.EmailField(null=True,blank=True,default='')
    def __str__(self):
        return self.user.username



