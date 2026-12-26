from django.contrib import admin
from django.urls import path 
from .import views

app_name= "home"
urlpatterns= [
    path('home/' , views.HomeView.as_view() , name= "home"),
    path('bucket/' , views.BucketView.as_view() , name= "bucket"),
    path('bucket/<path:key>/delete/' , views.DeleteBucket.as_view() , name= "delete_bucket"),
    path('bucket/<path:key>/download/' , views.DownloadBucket.as_view() , name= "download_bucket"),
]