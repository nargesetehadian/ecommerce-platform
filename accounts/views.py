from django.shortcuts import render , redirect 
from django.views import View 
import random
from . forms import RegisterForm , VerifyCode , LoginForm
from utils import send_otp_code
from .models import otp_Code , User 
from django.contrib import  messages
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import login , logout, authenticate
# Create your views here.

class RegisterView(View):
    regitser_form= RegisterForm

    def get(self , request):
        form= self.regitser_form()
        return render(request , "accounts/register.html" , {'form':form})

    def post(self , request):
        form= self.regitser_form(request.POST)
        if form.is_valid():
            otp_code= random.randint(1000 , 9999)
            send_otp_code(phone_number= form.cleaned_data["phone_number"] , code= otp_code)
            otp_Code.objects.create(phone_number= form.cleaned_data["phone_number"] , code= otp_code)
            request.session["user_registeration_info"]= {
                "phone_number": form.cleaned_data["phone_number"],
                "email": form.cleaned_data["email"],
                "full_name": form.cleaned_data["full_name"],
                "password": form.cleaned_data["password"]
            }
            return redirect("accounts:verify")
        return redirect("home:home")
    
class UserRegisterationVerifyCodeView(View):
    verify_code= VerifyCode
    def get(self , request):
        form= self.verify_code()
        return  render (request , "accounts/verify.html" , {'form':form})

    def post(self , request):
        user_session= request.session["user_registeration_info"]
        code_instance= otp_Code.objects.get(phone_number= user_session['phone_number'])
        form= self.verify_code(request.POST)
        if form.is_valid():
            cd= form.cleaned_data
            if cd['code'] != code_instance.code and code_instance.created_at + timedelta(minutes= 2) <= timezone.now():
                User.objects.create_user(user_session['phone_number'] , user_session['email'] ,
                                          user_session['full_name'] , user_session['password'])

                code_instance.delete()
                messages.success(request , "you registered")
            else:
                messages.error(request , "this code is wrong" , "danger")
                return redirect("accounts:register")

                
class UserLogin(View):
    login_form= LoginForm
    login_template= "accounts/login.html"

    def get(self , request):
        form= self.login_form()
        return render (request , self.login_template , {'form':form})

    def post(self , request):
        form= self.login_form(request.POST)
        if form.is_valid():
            cd= form.cleaned_data
            user= authenticate(request , phone_number= cd["phone"] , password= cd["password"])
            if user is not None:
                login(request , user)
                messages.success(request , "you are logged in.")
                return redirect ('home:home')
            else:
                messages.error(request , "your data is wrong")
                return render (request , self.login_template , {'form':form})
        else:
            return render (request , self.login_template , {'form':form})

class UserLogout(LoginRequiredMixin , View):
    def get(self , request):
        logout(request)
        messages.success(request , "you are loged out successfully")
        return redirect ('home:home')




