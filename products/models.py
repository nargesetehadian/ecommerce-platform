from django.db import models
from django.urls import reverse
from ckeditor.fields import RichTextField

# Create your models here.

class Category(models.Model):
    name= models.CharField(max_length=200)
    slug= models.SlugField(unique=True)
    sub_category= models.ForeignKey('self' , on_delete=models.CASCADE , related_name= "scategory" , blank=True , null=True)
    is_sub= models.BooleanField(default=False)
    class Meta:
        ordering= ["name"]

    def __str__(self):
        return f"{self.name}"

    def get_absolute_url(self):
        return reverse('home:category_filter' , args=[self.slug ,])


class Product(models.Model):
    category= models.ManyToManyField(Category , related_name="product")
    name=  models.CharField(max_length=200)
    slug= models.SlugField()
    image= models.ImageField(upload_to="products_img/" , null=True , blank=True)
    description= RichTextField
    price= models.IntegerField()
    available= models.BooleanField(default=True)
    created_at= models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now=True)

    class Meta:
        ordering= ('name',)

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse("products:product_detail" , args= [self.slug ,])



