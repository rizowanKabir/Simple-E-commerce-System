from django.contrib import admin
from .models import User,ProductCategory,ProductModel,AdminModel,OrderModel,ReviewModel,CustomerModel

# Register your models here.

admin.site.register([
    User,
    ProductCategory,
    ProductModel,
    AdminModel,
    OrderModel,
    ReviewModel,
    CustomerModel 
])
