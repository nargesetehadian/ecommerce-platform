from django.shortcuts import render , redirect
from django.views import View
from .cart import Cart
from products.models import Product
from . forms import CartAddForm , CopunApplyForm
from . models import Order , OrderItem , Copun
from django.contrib.auth.mixins import LoginRequiredMixin
from django.conf import settings
from shopp import settings
from django.contrib import messages
import requests
import json
import datetime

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
        form= CopunApplyForm()
        return render(request , 'orders/order.html' , {'order':order , 'form': form})

class OrderPayView(LoginRequiredMixin , View):
    def get(self , request , order_id):
        order= Order.objects.get(id=order_id)
        zp_req_headers={'accept': 'application/json' , 'content-type': 'application/json'}
        zp_request_data={
            "merchant_id": settings.ZP_MERCHANT_ID ,
            "amount": order.get_total_price(),
            "description": f"{order.user}-{order.created_at}",
            "metadata": {"mobile": f"{request.user.phone_number}" , "email": f"{request.user.email}"},
            "callback_url": "http://your-site.com/verify"
        }
        zp_request= requests.post(settings.ZP_API_REQUEST , data= json.dumps(zp_request_data) , headers= zp_req_headers)
        if zp_request.json()['data']['code'] == 100:
            zp_authority= zp_request.json()['data']['authority']
            return redirect(f"https://payment.zarinpal.com/pg/StartPay/{zp_authority}")
        else:
            messages.error(request , "something went wrong")
            return redirect('home:home')

class OrderVerifyView(LoginRequiredMixin, View):
    def get(self, request):
        order_id = request.session['order_pay']['order_id']
        order = Order.objects.get(id=order_id)
        zp_authority = request.GET.get("Authority")
        zp_status = request.GET.get("Status")
        if zp_status == "OK":
            zp_req_headers = {'accept' : 'application/json', 'content-type': 'application/json'}
            zp_req_data = {"merchant_id": settings.ZP_MERCHANT_ID,"amount": order.get_total_price(), "authority":zp_authority}
            zp_verity_req = requests.post(settings.ZP_API_VERIFY, data=json.dumps(zp_req_data), headers=zp_req_headers)

            if len(zp_verity_req.json()["error"]) == 0 and zp_verity_req.json()["data"]["code"] == 100:
                order.paid = True
                order.save()
                messages.success(request, "you paid successfully", "success")
                return redirect("home:home")
            else:
                zp_error_code = zp_verity_req.json()["errors"]["code"]
                zp_error_message = zp_verity_req.json()["errors"]["message"]
                messages.error(request, f"Error {zp_error_code}, {zp_error_message}..!", "danger")
                return redirect("home:home")
        else:
            messages.error(request, "Error, transaction aborted or something else is wrong..!", "danger")
            return redirect("home:home")

class CopunApplyView(View):
    copun_form= CopunApplyForm
    def post(self , request , order_id):
        now= datetime.datetime.now()
        form=self.copun_form(request.POST)
        if form.is_valid():
            code= form.cleaned_data['code']
            try:
                copun= Copun.objects.get(code__exact= code , valid_from__lte=now , valid_to__gte=now , active= True)

            except Copun.DoesNotExist:
                messages.error(request , "this code does noot exit")
                return redirect('orders:order_detail' , order_id)
