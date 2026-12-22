from django.db import models

# Create your models here.

class Category(models.Model):
    name= models.CharField(max_length=200)
    slug= models.SlugField(unique=True)

    class Meta:
        ordering= ["name"]

    def __str__(self):
        return f"{self.name}"


class Product(models.Model):
    category= models.ForeignKey(Category , on_delete=models.CASCADE , related_name="product")
    name=  models.CharField(max_length=200)
    slug= models.SlugField()
    #image= models.ImageField(upload_to="products_img/")
    description= models.TextField()
    price= models.IntegerField()
    available= models.BooleanField(default=True)
    created_at= models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now=True)

    class Meta:
        ordering= ('name',)

    def __str__(self):
        return self.name



