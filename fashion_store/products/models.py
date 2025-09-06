from django.db import models
# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

size_choice = [
    ("S","Small"),
    ("M","Medium"),
    ("L","Large"),
    ("XL","Extra Large")
]

class Product(models.Model):
    name = models.CharField(max_length=100)
    material = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10 , decimal_places=2)
    image = models.ImageField(upload_to=("products/"))
    size = models.CharField(max_length=100, choices=size_choice)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")
    
    def __str__(self):
        return self.name 