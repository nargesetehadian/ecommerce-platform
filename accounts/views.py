from django.shortcuts import render
from django.views import View
from . forms import RegisterForm

# Create your views here.

class RegisterView(View):
    regitser_form= RegisterForm

    def get(self , request):
        form= self.regitser_form()
        return render(request , "accounts/register.html" , {'form':form})

    def post(self , request):
        pass