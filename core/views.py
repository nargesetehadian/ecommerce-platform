from django.shortcuts import render , redirect
from django.views import View
from products.models import Product , Category
from . import tasks
from django.contrib import messages
from utils import IsAdminUserMixin


class HomeView(View):
    def get(self , request):
        products= Product.objects.filter(available=True)
        categories= Category.objects.all()
        return render (request , 'core/home.html' , {'products':products , 'categories':categories})

class BucketView(IsAdminUserMixin , View):
    template_name= "core/bucket.html"
    def get(self , request):
        objects= tasks.get_all_bucket_objects()
        return render(request , self.template_name , {'objects':objects})

class DeleteBucket(View):
    def get(self , request , key):
        tasks.delete_object_task.delay(key)
        messages.success(request , "bucket object deleted successfully")
        return redirect("home:bucket")


class DownloadBucket(View):
    def get(self , request , key):
        tasks.download_object_task.delay(key)
        messages.success(request , "downloading bucket object successfully")
        return redirect("home:bucket")