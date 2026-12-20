from django import forms
from . models import User
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import ReadOnlyPasswordHashField

class UserCreationForm(forms.ModelForm):
    password1= forms.CharField(label='password')
    password2= forms.CharField(label='confirm_password')

    class Meta:
        model= User
        fields= ('email' , 'phone_numser' , 'full_name')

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

        