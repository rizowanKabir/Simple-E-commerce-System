from django import forms
from .models import User,AdminModel,ProductCategory,ProductModel,OrderModel,CustomerModel,ReviewModel
from django.contrib.auth.forms import UserCreationForm

# create forms here.

class RegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email','password1','password2','user_type']

class AdminProfileForm(forms.ModelForm):
    class Meta:
        model = AdminModel
        fields = "__all__"
        exclude = ['user']      

class CustomerProfileForm(forms.ModelForm):
    class Meta:
        model = CustomerModel
        fields = "__all__"
        exclude = ['user']     

class CategoryForm(forms.ModelForm):
    class Meta:
        model = ProductCategory
        fields = '__all__'
        exclude = ['created_by']     

class ProductForm(forms.ModelForm):
    class Meta:
        model = ProductModel
        fields = "__all__"
        exclude = ['created_by']
                         



