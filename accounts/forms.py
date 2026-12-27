from django import forms
from . models import User , otp_Code
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import ReadOnlyPasswordHashField

class UserCreationForm(forms.ModelForm):
    password1= forms.CharField(label='password')
    password2= forms.CharField(label='confirm_password')

    class Meta:
        model= User
        fields= ('email' , 'phone_number' , 'full_name')

    def clean_password2(self):
        cd= self.cleaned_data
        if self.password1 and self.password2 and cd['password1']!=cd['password2']:
            raise ValidationError("password did not match")

    def save(self, commit = True):
        user= super().save(commit=False)
        user.save_password(self.cleaned_data['password1'])
        if commit==True :
            user.save()

        return user

class UserChangeForm(forms.ModelForm):
    password= ReadOnlyPasswordHashField()

    class Meta:
        model=  User
        fields=('email' , 'phone_number' , 'full_name' , 'password' , 'last_login')


class RegisterForm(forms.Form):
    phone_number= forms.CharField(max_length=11 , widget=forms.TextInput(attrs={'class': 'form-control rounded-3 py-2'}))
    email= forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control rounded-3 py-2'}))
    full_name= forms.CharField(max_length=200 ,  widget=forms.TextInput(attrs={'class': 'form-control rounded-3 py-2'}))
    password= forms.CharField(  widget=forms.PasswordInput(
        attrs={'class': 'form-control rounded-3 py-2'}
    ))

    def clean_phone(self):
        phone= self.cleaned_data['phone_number']
        user= User.objects.filter(phone_number= phone).exists()
        if user:
            raise ValidationError("this phone alredy exists")
        otp_Code.objects.filter(phone_number=phone).delete
        return phone

    def clean_email(self):
        email= self.cleaned_data['email']
        user= User.objects.filter(email=email).exists()
        if user:
            ValidationError("this email already exists")

class VerifyCode(forms.Form):
    code= forms.CharField(max_length=4)

class LoginForm(forms.Form):
    phone= forms.CharField(max_length=11,
                           widget=forms.TextInput(attrs={
                            'class': 'form-control rounded-3 py-2',
                            'placeholder': 'Enter your username',
        }))
    password= forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control rounded-3 py-2',
            'placeholder': 'Enter your password',
        })
    )