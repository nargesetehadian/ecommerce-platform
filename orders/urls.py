from django.contrib import admin
from django.urls import path
from .  import views

app_name= "orders"
urlpatterns= [
    path('cart/' , views.CartView.as_view() , name= "cart"),
    path('cart/add/<int:product_id>/' , views.CartAddView.as_view() , name= "add_cart"),
    path('cart/remove/<int:product_id>/' , views.CartRemoveView.as_view() , name= "remove_cart"),
    #orders
    path('create/' , views.CreateOrderView.as_view() , name= "create_order"),
    path('detail/<int:order_id>' , views.OrderDetailView.as_view() , name= "order_detail"),
    path('pay/<int:order_id>/' , views.OrderPayView.as_view() , name= "order_pay"),
    path('apply/<int:order_id>/' , views.CopunApplyView.as_view() , name= "apply_copun")
]