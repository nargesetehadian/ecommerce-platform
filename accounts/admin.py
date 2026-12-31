from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin 
from .forms import UserChangeForm , UserCreationForm
from django.contrib.auth.models import  Group
from .models import User , otp_Code

# Register your models here.
class UserAdmin(BaseUserAdmin):
    form= UserChangeForm
    add_form= UserCreationForm

    list_display= ["full_name" , "email" , "phone_number" , "is_admin"]
    list_filter= ["is_admin" , "is_active"]

    fieldsets= [
        [None , {"fields": ["full_name" , "email" , "phone_number"]}],
        ["permisions" , {"fields": ["is_active" , "is_admin" , "is_superuser" , "last_login" , "is_staff" , "groups" , "user_permissions"]}]
    ]

    add_fieldsets= [
        [None , {"fields": ["phone_number" , "full_name" , "email" , "password1" , "password2"]}]
    ]
    filter_horizontal= ["groups" , "user_permissions"]
    ordering= ["full_name"]
    search_fields= ["full_name" , "phone_number"]

admin.site.register(User , UserAdmin)

@admin.register(otp_Code)
class otp_CodeAdmin(admin.ModelAdmin):
    list_display=["phone_number" , "code" , "created_at"]