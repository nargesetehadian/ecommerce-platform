from django.shortcuts import render
from django.views import View
from .models import Product 
from orders.forms import CartAddForm

# Create your views here.
class ProductDetail(View):
    def get(self , request , slug):
        product= Product.objects.get(slug=slug)
        form= CartAddForm()
        return render (request , "products/detail.html" , {'product':product , 'form': form})
