from django.contrib import admin
from django.urls import path
from .views import home,login_view,register_view,cart,product_detail,product,logout_view
urlpatterns = [
    path('',home,name="home" ),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('register/',register_view,name="register"),
    path('cart/',cart,name="cart"),
    path('product/', product, name='product'),
    path('product/full/<slug:slug>/', product_detail, name='product_detail'),
    path('category/<slug:category_slug>/', product, name='products_by_category')
]

