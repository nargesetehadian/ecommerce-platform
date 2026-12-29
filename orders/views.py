from django.shortcuts import render , redirect
from django.views import View
from .cart import Cart
from products.models import Product
from . forms import CartAddForm
from . models import Order , OrderItem
from django.contrib.auth.mixins import LoginRequiredMixin
# Create your views here.
class CartView(View):
    def get(self , request):
        cart= Cart(request)

        return render(request , 'orders/cart.html' , {'cart':cart})

class CartAddView(View):
    def post(self , request , product_id):
        cart= Cart(request)
        product= Product.objects.get(id= product_id)
        form= CartAddForm(request.POST)
        if form.is_valid():
            cart.add(product , form.cleaned_data['quantity'])

        return redirect ('orders:cart')

class CartRemoveView(View):
    def get(self , request , product_id):
        product= Product.objects.get(id= product_id)
        cart= Cart(request)
        cart.remove(product)
        return redirect ('orders:cart')

class CreateOrderView(View):
    def get(self , request):
        cart= Cart(request)
        order= Order.objects.create(user= request.user)
        for item in cart:
            OrderItem.objects.create(order=order , product= item['product'] , price= item['price'] , quantity= item['quantity'])
        cart.clear()
        return redirect ('orders:order_detail' , order_id=order.id)

class OrderDetailView(LoginRequiredMixin , View):
    def get(self , request , order_id):
        order=  Order.objects.get(id=order_id)
        return render(request , 'orders/order.html' , {'order':order})
