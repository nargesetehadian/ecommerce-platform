from django.db import models
from accounts.models import User
from products.models import Product
from django.core. validators import MaxValueValidator , MinValueValidator


class Order(models.Model):
    user= models.ForeignKey(User , on_delete= models.CASCADE , related_name= "orders")
    paid= models.BooleanField(default= False)
    created_at= models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now=True)
    discount= models.IntegerField(blank=True , null= True , default= None)

    class Meta:
          ordering= ['paid' , "-updated_at"]

    def __str__(self):
          return f"{self.user}"

    def get_total_price(self):
          total= sum(item.get_cost() for item in self.order_item.all())
          if self.discount:
               discount_price= (self.discount/100) * total
               return total - discount_price
          return total
          

class OrderItem(models.Model):
     order= models.ForeignKey(Order , on_delete= models.CASCADE , related_name= "order_item")
     product= models.ForeignKey(Product , on_delete= models.CASCADE)
     price= models.PositiveIntegerField()
     quantity= models.PositiveSmallIntegerField()

     class Meta:
          ordering= ['price']

     def __str__(self):
          return f"{self.oorder}-{self.product}"

     def get_cost(self):
          return self.price * self.quantity


class Copun(models.Model):
     code= models.CharField(max_length=30 , unique= True)
     valid_from= models.DateTimeField()
     valid_to= models.DateTimeField()
     discount= models.IntegerField(validators= [MaxValueValidator(90) , MinValueValidator(0)])
     active= models.BooleanField(default=False)

     def __str__(self):
          return f"{self.code}"

     

