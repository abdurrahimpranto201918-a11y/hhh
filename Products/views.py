from django.shortcuts import render

from .models import Product


def product(request):
    products = Product.objects.select_related('category').order_by('-created')
    return render(request, 'product/product.html', {'products': products})
