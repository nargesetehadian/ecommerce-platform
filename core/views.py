from django.shortcuts import render
from django.views import View
from products.models import Product , Category
from . import tasks

class HomeView(View):
    def get(self , request):
        products= Product.objects.filter(available=True)
        return render (request , 'core/home.html' , {'products':products})

class BucketView(View):
    remolate_name= "core/bucket.html"
    def get(self , request):
        objects= tasks.get_all_bucket_objects()
        return render(request , self.template_name , {'objects':objects})
