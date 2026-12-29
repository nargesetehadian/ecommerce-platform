from django.db import models
from accounts.models import User

class Order(models.Model):
     user= models.ForeignKey(User , on_delete= models.CASCADE , related_name= "orders")
     paid= models.BooleanField(default= False)
     created_at= models.DateTimeField(auto_now_add=True)
     updated_at= models.DateTimeField(auto_now=True)

     class Meta:
          ordering= ['paid' , "-updated_at"]

     def __str__(self):
          return f"{self.user}"
