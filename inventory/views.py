from django.shortcuts import render
from .models import Product

def product_list(request):
    products = Product.objects.all().select_related('category')
    return render(request, 'product_list.html', {'products': products})
