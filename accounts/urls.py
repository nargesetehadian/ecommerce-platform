from django.contrib import admin
from django.urls import path , include
from . import views
app_name= "accounts"

urlpatterns = [
    path('register/' , views.RegisterView.as_view() , name= "register"),
    path('verify/' , views.UserRegisterationVerifyCodeView.as_view() , name="verify"),
]