from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from .cart import Cart
from .models import Order, OrderItem
from shop.models import Product, Category


def cart_detail(request):
    cart = Cart(request)
    categories = Category.objects.all()
    return render(request, 'cart/cart.html', {'cart': cart, 'categories': categories})


def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))
    cart.add(product, quantity)
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'count': len(cart), 'total': str(cart.get_total())})
    messages.success(request, f'"{product.name}" added to cart!')
    return redirect('cart:detail')


def cart_remove(request, product_id):
    cart = Cart(request)
    cart.remove(product_id)
    return redirect('cart:detail')


def cart_update(request, product_id):
    cart = Cart(request)
    quantity = int(request.POST.get('quantity', 1))
    cart.update(product_id, quantity)
    return redirect('cart:detail')


def checkout(request):
    cart = Cart(request)
    categories = Category.objects.all()
    if len(cart) == 0:
        messages.warning(request, 'Your cart is empty!')
        return redirect('cart:detail')

    if request.method == 'POST':
        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            full_name=request.POST['full_name'],
            email=request.POST['email'],
            phone=request.POST['phone'],
            address=request.POST['address'],
            city=request.POST['city'],
            postal_code=request.POST.get('postal_code', ''),
            notes=request.POST.get('notes', ''),
            total_price=cart.get_total(),
        )
        for item in cart:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                quantity=item['quantity'],
                price=item['price'],
            )
        cart.clear()
        return redirect('cart:order_success', pk=order.pk)

    return render(request, 'cart/checkout.html', {'cart': cart, 'categories': categories})


def order_success(request, pk):
    order = get_object_or_404(Order, pk=pk)
    categories = Category.objects.all()
    return render(request, 'cart/order_success.html', {'order': order, 'categories': categories})
