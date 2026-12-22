
from django.contrib import admin
from django.urls import path 
from . import views

app_name="products"
urlpatterns = [
    path('<slug:slug>/' , views.ProductDetail.as_view() , name= "product_detail")
] 