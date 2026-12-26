from django.contrib import admin
from django.urls import path 
from .import views

urlpatterns= [
    path('home/' , views.HomeView.as_view() , name= "home"),
    path('bucket/' , views.BucketView.as_view() , name= "bucket")
]