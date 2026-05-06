from django.shortcuts import render
from .models import Product
from category.models import Category

def store(request, category_slug=None):

    if category_slug:
        products = Product.objects.filter(category__slug=category_slug)
    else:
        products = Product.objects.all()

    return render(request, 'store/store.html', {
        'products': products,
    })

def product_detail(request, category_slug, product_slug):
    single_product = Product.objects.get(
        category__slug=category_slug,
        slug=product_slug
    )

    return render(request, 'store/product_detail.html', {
        'single_product': single_product,
    })