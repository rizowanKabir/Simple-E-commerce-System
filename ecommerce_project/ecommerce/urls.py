from django.contrib import admin
from django.urls import path
from .import views

# urls create here.

urlpatterns = [
    #path("admin/", admin.site.urls),
    path('',views.registration_page,name='registration_page'),
    path('login/',views.login_page,name='login_page'),
    path('dashboard/', views.dashboard,name='dashboard'),
    path('logout/',views.logout_page,name='logout_page'),
    path('profile/',views.profile_page,name='profile_page'),
    path('update_profile/',views.update_profile,name='update_profile'),
    path('category_list/',views.category_list,name='category_list'),
    path('add_category/',views.add_category,name='add_category'),
    path('update_category/<str:id>/', views.update_category,name='update_category'),
    path('delete_category/<str:id>/', views.delete_category,name='delete_category'),

    path('product_list/',views.product_list,name='product_list'),
    path('product/<str:id>/',views.product_detail,name='product_detail'),
    path('add_product/',views.add_product,name='add_product'),
    path('update_product/<str:id>/', views.update_product,name='update_product'),
    path('delete_product/<str:id>/', views.delete_product,name='delete_product'),
    
    # Cart and Checkout
    path('cart/', views.view_cart, name='view_cart'),
    path('cart/add/<str:id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<str:id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout, name='checkout'),
    
    # Orders
    path('my_orders/', views.my_orders, name='my_orders'),
    path('manage_orders/', views.manage_orders, name='manage_orders'),
]
