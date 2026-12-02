from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from cart.models import Order
from shop.models import Category


def register(request):
    categories = Category.objects.all()
    if request.user.is_authenticated:
        return redirect('shop:home')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome, {user.username}! Account created successfully.')
            return redirect('shop:home')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form, 'categories': categories})


def login_view(request):
    categories = Category.objects.all()
    if request.user.is_authenticated:
        return redirect('shop:home')
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect(request.GET.get('next', 'shop:home'))
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form, 'categories': categories})


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('shop:home')


@login_required
def profile(request):
    orders = Order.objects.filter(user=request.user)
    categories = Category.objects.all()
    return render(request, 'accounts/profile.html', {'orders': orders, 'categories': categories})
