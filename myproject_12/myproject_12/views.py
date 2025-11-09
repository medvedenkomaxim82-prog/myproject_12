from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import RegisterForm, LoginForm, ProductForm
from .models import Product, ProductList

# Перевірка, чи користувач адмін
def admin_required(view_func):
    return user_passes_test(lambda u: u.is_superuser)(view_func)

# Головна сторінка
def home(request):
    main_list = ProductList.objects.filter(list_type='main').first()
    top_list = ProductList.objects.filter(list_type='top').first()
    main_products = main_list.products.all() if main_list else []
    top_products = top_list.products.all() if top_list else []
    return render(request, 'home.html', {
        'main_products': main_products,
        'top_products': top_products
    })

# Реєстрація
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

# Логін
def login_view(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

# Лог аут
def logout_view(request):
    logout(request)
    return redirect('home')

# Додавання нового товару (тільки для адміна)
@login_required
@admin_required
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProductForm()
    return render(request, 'add_product.html', {'form': form})

# Адмінська сторінка для списків
@login_required
@admin_required
def manage_lists(request):
    main_list, _ = ProductList.objects.get_or_create(list_type='main')
    top_list, _ = ProductList.objects.get_or_create(list_type='top')
    products = Product.objects.all()
    return render(request, 'manage_lists.html', {
        'main_list': main_list,
        'top_list': top_list,
        'products': products
    })
