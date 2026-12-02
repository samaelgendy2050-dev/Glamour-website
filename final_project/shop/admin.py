from django.contrib import admin
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'rating', 'is_featured', 'is_new', 'is_bestseller']
    list_filter = ['category', 'is_featured', 'is_new', 'is_bestseller']
    list_editable = ['is_featured', 'is_new', 'is_bestseller']
    search_fields = ['name', 'description']
