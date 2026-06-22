from django.shortcuts import render
from .models import Product

def home(request):
    products = Product.objects.all()
    return render(request, 'store/home.html', {
        'products': products
    })

def product_detail(request, pk):
    product = Product.objects.get(id=pk)
    return render(request, 'store/product_detail.html', {
        'product': product
    })

def cart(request):
    return render(request, 'store/cart.html')