from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):

    USER_TYPES = [
        ('Admin','Admin'),
        ('Customer','Customer')
    ]
    user_type = models.CharField(choices=USER_TYPES,max_length=100,null=True)

    def __str__(self):
        return f"{self.username} _ {self.user_type}"
    
class AdminModel(models.Model):

    user = models.OneToOneField(User,on_delete=models.CASCADE, related_name='admin_info',null=True)
    name = models.CharField(max_length=100,null=True)
    address = models.TextField(null=True)
    contact = models.CharField(max_length=100,null=True)

    def __str__(self):
        return f"{self.name}"
    
    
class CustomerModel(models.Model):

    user = models.OneToOneField(User,related_name='customer_info',null=True,on_delete=models.CASCADE)
    name = models.CharField(max_length=100,null=True)
    address = models.TextField(null=True)
    contact = models.CharField(max_length=100,null=True)

    def __str__(self):
        return f"{self.name}"    
    
class ProductCategory(models.Model):

    name = models.CharField(max_length=100,null=True)
    description = models.TextField(null=True)  
    created_by = models.ForeignKey(User, on_delete=models.CASCADE,related_name='product_category',null=True)

    def __str__(self):
        return f"{self.name}"
    
    
class ProductModel(models.Model):

    created_by = models.ForeignKey(User, on_delete=models.CASCADE,related_name='product_info',null=True)
    name = models.CharField(max_length=100,null=True)
    description = models.TextField(null=True) 
    category = models.ForeignKey(ProductCategory,on_delete=models.SET_NULL,null=True)
    price = models.FloatField(null=True)
    stock = models.PositiveIntegerField(null=True)
    product_image = models.ImageField(upload_to='media/product_image',null=True)

    def __str__(self):
        return self.name
    
class OrderModel(models.Model):

    PAYMENT_METHOD_TYPES = [
        ('Bkash','Bkash'),
        ('Nagad','Nagad'),
        ('Cash on Delivery','Cash on Delivery')
    ]
    STATUS_TYPES = [
        ('Pending','Pending'),
        ('Processing', 'Processing'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled')
    ]
    order_by = models.ForeignKey(User,on_delete=models.CASCADE,null=True,related_name='order_info')
    
    # Shipping Information
    shipping_address = models.TextField(null=True)
    division = models.CharField(max_length=50, null=True)
    city = models.CharField(max_length=50, null=True)
    zip_code = models.CharField(max_length=20, null=True)
    contact_number = models.CharField(max_length=20, null=True)

    total_amount = models.FloatField(null=True)
    payment_method = models.CharField(choices=PAYMENT_METHOD_TYPES,max_length=100,null=True)
    transaction_details = models.CharField(max_length=100,null=True, blank=True)
    order_status = models.CharField(choices=STATUS_TYPES,max_length=100,default='Pending')
    created_at = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f"Order #{self.id} by {self.order_by.username} - ৳{self.total_amount}"

class OrderItem(models.Model):
    order = models.ForeignKey(OrderModel, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(ProductModel, on_delete=models.SET_NULL, null=True)
    price = models.FloatField(null=True)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity}x {self.product.name} in Order #{self.order.id}"

class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cart for {self.user.username}"
    
    @property
    def total_price(self):
        return sum(item.total_price for item in self.items.all())

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(ProductModel, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity}x {self.product.name} in Cart"
    
    @property
    def total_price(self):
        return self.quantity * self.product.price

class ReviewModel(models.Model):
    product = models.ForeignKey(ProductModel,on_delete=models.SET_NULL,null=True)  
    rating = models.PositiveIntegerField(null=True)
    comments = models.TextField(null=True)  

    def __str__(self):
        return f"{self.product.name} _ {self.rating}"  
    
    



    
    
