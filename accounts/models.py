from django.db import models
from django.contrib.auth.models import AbstractBaseUser , PermissionsMixin
from . managers import UserManager
# Create your models here.
class User(AbstractBaseUser , PermissionsMixin):
    email= models.EmailField(unique=True)
    full_name= models.CharField(max_length=200)
    phone_number= models.CharField(max_length=11 , unique=True)
    is_admin= models.BooleanField(default=False)
    is_active= models.BooleanField(default=True)
    objects= UserManager()
    is_staff=models.BooleanField(default=False)
    USERNAME_FIELD= 'phone_number'
    REQUIRED_FIELDS= ('email' , 'full_name')

    def __str__(self):
        return f"{self.full_name} , {self.phone_number}"

    def has_perm(self, perm, obj = None):
        return True
    
    def has_module_perms(self, app_label):
        return True


class otp_Code(models.Model):
    phone_number= models.CharField(max_length=11 , unique=True)
    code= models.PositiveSmallIntegerField()
    created_at= models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.phone_number}-{self.code}-{self.created_at}"