from django.db import models
from django.contrib.auth.models import AbstractBaseUser
from . managers import UserManager
# Create your models here.
class User(AbstractBaseUser):
    email= models.EmailField(unique=True)
    full_name= models.CharField(max_length=200)
    phone_number= models.CharField(max_length=11 , unique=True)
    is_admin= models.BooleanField(default=False)
    is_active= models.BooleanField(default=True)
    objects= UserManager()

    USERNAME_FIELD= 'phone_number'
    REQUIRED_FIELDS= ('email' , 'full_name')

    def __str__(self):
        return self.full_name