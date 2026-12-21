from django.shortcuts import render , redirect 
from django.views import View 
import random
from . forms import RegisterForm , VerifyCode
from utils import send_otp_code
from .models import otp_Code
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
            return redirect("accounts:verify_code")
        return redirect("home:home")
    
class UserRegisterationVerifyCodeView(View):
    verify_code= VerifyCode
    def get(self , request):
        form= self.verify_code()
        return  render (request , "accounts/verify.html" , {'form':form})

    def post(self , request):
        form= self.verify_code(request.POST)
        if form.is_valid():
            pass

