from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import RegistrationForm,AdminProfileForm,CustomerProfileForm,CategoryForm,ProductForm
from .models import User,AdminModel,ProductCategory,ProductModel,OrderModel,ReviewModel,CustomerModel, Cart, CartItem, OrderItem
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required


# Create your views here.


def registration_page(request):
    if request.method == 'POST':
        form_data = RegistrationForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            messages.success(request,'Account Created Successfully')
            return redirect('login_page')
             
    form_data = RegistrationForm()
    context_dict = {
        'form_data':form_data,
        'form_title':"User Registration Form",
        'form_btn':"Registration"
    }
    return render(request,'master/base_form.html',context_dict)

def login_page(request):

     if request.method == 'POST':
         form_data = AuthenticationForm(request,request.POST)
         if form_data.is_valid():
             user = form_data.get_user()
             login(request,user)
             messages.success(request,'logged in successfully')
             return redirect('dashboard')
     form_data = AuthenticationForm()
     context_dict = {
         'form_data':form_data,
        'form_title':"User Login Form",
        'form_btn':"Login"
    }
     return render(request,'master/base_form.html',context_dict)

@login_required
def logout_page(request):
    logout(request)
    messages.success(request,'logged out successfully')
    return redirect('login_page')

@login_required
def dashboard(request):
    
    return render(request,'dashboard.html')

@login_required
def profile_page(request):
    current_user = request.user
    profile_data = None

    if current_user.user_type == 'Admin':
        try:
            profile_data = current_user.admin_info
        except:
            profile_data = None
    else:
        try:
            profile_data = current_user.customer_info
        except:
            profile_data = None

    context_dict = {
        'profile_data': profile_data,
    }
    return render(request, 'profile.html', context_dict)

@login_required
def update_profile(request):
     current_user = request.user
     if current_user.user_type == 'Admin':
         try:
             user_data = request.user.admin_info
         except:
             user_data = None
         if request.method == 'POST':
             form_data = AdminProfileForm(request.POST, instance=user_data)
             if form_data.is_valid():
                 data = form_data.save(commit=False) 
                 data.user = current_user
                 data.save()
                 messages.success(request, 'Profile updated successfully')
                 return redirect('profile_page')

         form_data = AdminProfileForm(instance=user_data)
     else:
         try:
             user_data = request.user.customer_info
         except:
             user_data = None

         if request.method == 'POST':
             form_data = CustomerProfileForm(request.POST, instance=user_data)
             if form_data.is_valid():
                 data = form_data.save(commit=False) 
                 data.user = current_user
                 data.save()
                 messages.success(request, 'Profile updated successfully')
                 return redirect('profile_page')    

         form_data = CustomerProfileForm(instance=user_data)    

     context_dict = {
         'form_data':form_data,
        'form_title':f"Update Profile Info for {current_user.user_type}",
        'form_btn':"Update"
    }
     return render(request,'master/base_form.html',context_dict)

# -----------------Product Management------------------------#

@login_required
def category_list(request):
    category_data = ProductCategory.objects.filter(created_by=request.user)
    context_dict = {
        'category_data':category_data
    }  
    return render(request,'category_list.html',context_dict)

@login_required
def add_category(request):
     if request.method == 'POST':
         form_data = CategoryForm(request.POST)
         if form_data.is_valid():
             data = form_data.save(commit=False)
             data.created_by = request.user
             data.save()
             messages.success(request, 'Category added successfully')
             return redirect('category_list')
     form_data = CategoryForm()
     context_dict = {
        'form_data':form_data,
        'form_title':"Category Info Form",
        'form_btn':"Add Category"
     }
     return render(request,'master/base_form.html',context_dict)

@login_required
def update_category(request,id):
     try:
         category_data = ProductCategory.objects.get(id=id)
     except:
         category_data = None

     if request.method == 'POST':
         form_data = CategoryForm(request.POST, instance=category_data)
         if form_data.is_valid():
             data = form_data.save(commit=False)
             data.created_by = request.user
             data.save()
             messages.success(request, 'Category updated successfully')
             return redirect('category_list')
     form_data = CategoryForm(instance=category_data)
     context_dict = {
        'form_data':form_data,
        'form_title':"Update Category Info",
        'form_btn':"Update Category"
     }
     return render(request,'master/base_form.html',context_dict)

@login_required
def delete_category(request,id):
    try:
        category_data = ProductCategory.objects.get(id=id)
        category_data.delete()
        messages.success(request, 'Category deleted successfully')
    except:
        messages.error(request, 'Category not found')
    return redirect('category_list') 

@login_required
def add_product(request):
     if request.method == 'POST':
         form_data = ProductForm(request.POST, request.FILES)
         if form_data.is_valid():
             data = form_data.save(commit=False)
             data.created_by = request.user
             data.save()
             messages.success(request, 'Product added successfully')
             return redirect('product_list')
     form_data = ProductForm()
     context_dict = {
        'form_data':form_data,
        'form_title':"Add Product Info",
        'form_btn':"Add Product"
     }
     return render(request,'master/base_form.html',context_dict)   


@login_required
def update_product(request,id):
     try:
         product_data = ProductModel.objects.get(id=id)
     except:
         product_data = None

     if request.method == 'POST':
         form_data = ProductForm(request.POST, request.FILES ,instance=product_data)
         if form_data.is_valid():
             data = form_data.save(commit=False)
             data.created_by = request.user
             data.save()
             messages.success(request, 'Product updated successfully')
             return redirect('product_list')
         
     form_data = ProductForm(instance=product_data)
     context_dict = {
        'form_data':form_data,
        'form_title':"Update Product Info",
        'form_btn':"Update Product"
     }
     return render(request,'master/base_form.html',context_dict)

@login_required
def delete_product(request,id):
    try:
        product_data = ProductModel.objects.get(id=id)
        product_data.delete()
        messages.success(request, 'Product deleted successfully')
    except:
        messages.error(request, 'Product not found')
    return redirect('product_list') 

@login_required
def product_list(request):
    
    product_data = ProductModel.objects.all()

    context_dict = {
        'product_data':product_data,
    }
    return render(request,'product_list.html',context_dict)

@login_required
def product_detail(request, id):
    try:
        product = ProductModel.objects.get(id=id)
    except:
        messages.error(request, 'Product not found')
        return redirect('product_list')
    return render(request, 'product_detail.html', {'product': product})

@login_required
def view_cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    return render(request, 'cart.html', {'cart': cart})

@login_required
def add_to_cart(request, id):
    product = ProductModel.objects.get(id=id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    
    cart_item, item_created = CartItem.objects.get_or_create(cart=cart, product=product)
    
    if not item_created:
        cart_item.quantity += 1
        cart_item.save()
        
    messages.success(request, f"{product.name} added to your cart.")
    return redirect('view_cart')

@login_required
def remove_from_cart(request, id):
    try:
        cart_item = CartItem.objects.get(id=id, cart__user=request.user)
        cart_item.delete()
        messages.success(request, "Item removed from cart.")
    except:
        pass
    return redirect('view_cart')

@login_required
def checkout(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    if not cart.items.exists():
        messages.error(request, "Your cart is empty.")
        return redirect('product_list')
        
    if request.method == 'POST':
        payment_method = request.POST.get('payment_method')
        transaction_details = request.POST.get('transaction_details', '')
        
        # Shipping info
        shipping_address = request.POST.get('shipping_address')
        division = request.POST.get('division')
        city = request.POST.get('city')
        contact_number = request.POST.get('contact_number')
        
        # Calculate totals + shipping (e.g., inside Dhaka 60, outside 120)
        shipping_cost = 60 if division.lower() == 'dhaka' else 120
        total_amount = cart.total_price + shipping_cost
        
        # Create Order
        order = OrderModel.objects.create(
            order_by=request.user,
            shipping_address=shipping_address,
            division=division,
            city=city,
            contact_number=contact_number,
            total_amount=total_amount,
            payment_method=payment_method,
            transaction_details=transaction_details,
            order_status='Pending'
        )
        
        # Move items from cart to order
        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=item.product,
                price=item.product.price,
                quantity=item.quantity
            )
            
        # Clear Cart
        cart.items.all().delete()
        
        messages.success(request, "Order placed successfully!")
        return redirect('my_orders')

    return render(request, 'checkout.html', {'cart': cart})

@login_required
def my_orders(request):
    orders = OrderModel.objects.filter(order_by=request.user).order_by('-created_at')
    return render(request, 'order_history.html', {'orders': orders})

@login_required
def manage_orders(request):
    if request.user.user_type != 'Admin':
        messages.error(request, "Access Denied.")
        return redirect('dashboard')
        
    orders = OrderModel.objects.all().order_by('-created_at')
    return render(request, 'manage_orders.html', {'orders': orders})
