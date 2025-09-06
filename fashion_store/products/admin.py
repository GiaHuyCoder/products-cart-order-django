from django.contrib import admin
from .models import Product,Category
# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    list_display = ("name","material","price","image","size","category")
    list_filter = ("category","size")
    list_field = ("name","material")

admin.site.register(Product,ProductAdmin)
admin.site.register(Category)
