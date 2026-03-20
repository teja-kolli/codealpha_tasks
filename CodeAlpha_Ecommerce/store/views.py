
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404,redirect
from .models import Product, Category
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
@login_required
def cart(request):
    return render(request,'cart.html')
def home(request):
    products = Product.objects.filter(available=True)
    categories = Category.objects.all()
    return render(request, 'home.html', {
        'products': products,
        'categories': categories
    })
# 🛍 Products Page with Category Filter
@login_required
def product(request, category_slug=None):
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)

    selected_category = None
    if category_slug:
        selected_category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=selected_category)

    return render(request, 'product.html', {
        'products': products,
        'categories': categories,
        'selected_category': selected_category
    })
def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, available=True)

    return render(request, 'product_detail.html', {
        'product': product
    })

def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Check if username exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()
        messages.success(request, "Account created successfully")
        return redirect('login')
    return render(request, 'register.html')
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  # Change to your home page name
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')
    return render(request, 'login.html')
def logout_view(request):
    logout(request)
    return redirect('home')