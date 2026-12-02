from django.shortcuts import render, get_object_or_404
from .models import Category, Product


def home(request):
    featured_products = Product.objects.filter(is_featured=True)[:6]
    new_arrivals = Product.objects.filter(is_new=True)[:4]
    bestsellers = Product.objects.filter(is_bestseller=True)[:4]
    categories = Category.objects.all()

    context = {
        'featured_products': featured_products,
        'new_arrivals': new_arrivals,
        'bestsellers': bestsellers,
        'categories': categories,
    }
    return render(request, 'shop/home.html', context)


def product_list(request):
    categories = Category.objects.all()
    selected_category = request.GET.get('category', '')

    if selected_category:
        products = Product.objects.filter(category__slug=selected_category)
        active_category = get_object_or_404(Category, slug=selected_category)
    else:
        products = Product.objects.all()
        active_category = None

    context = {
        'products': products,
        'categories': categories,
        'active_category': active_category,
        'selected_category': selected_category,
        'total_count': products.count(),
    }
    return render(request, 'shop/product_list.html', context)


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    related = Product.objects.filter(category=product.category).exclude(pk=pk)[:4]

    context = {
        'product': product,
        'related_products': related,
        'categories': Category.objects.all(),
    }
    return render(request, 'shop/product_detail.html', context)


def about(request):
    categories = Category.objects.all()
    total_products = Product.objects.count()
    context = {
        'categories': categories,
        'total_products': total_products,
    }
    return render(request, 'shop/about.html', context)


def contact(request):
    categories = Category.objects.all()
    success = False
    if request.method == 'POST':
        success = True
    context = {
        'categories': categories,
        'success': success,
    }
    return render(request, 'shop/contact.html', context)


def favorites(request):
    all_products = Product.objects.select_related('category').all()
    categories = Category.objects.all()
    return render(request, 'shop/favorites.html', {
        'all_products': all_products,
        'categories': categories,
    })
