from django.shortcuts import render
from django.views import View
from .models import Product 

# Create your views here.
class ProductDetail(View):
    def get(self , request , slug):
        product= Product.objects.get(slug=slug)
        return render (request , "products/detail.html" , {'product':product})
