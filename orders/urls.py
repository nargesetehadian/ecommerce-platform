from django.contrib import admin
from django.urls import path
from .  import views

urlpatterns= [
    path('cart/' , views.CartView.as_view() , name= "cart"),
    path('cart/add/<int:product_id>/' , views.CartAddView.as_view() , name= "add_cart"),
]