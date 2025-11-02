from django.shortcuts import render
from .models import Product

def home(request):
   
    products = Product.objects.filter(best_collection=False)
    return render(request, 'shop/home.html', {'products': products})

def about(request):
    return render(request, 'shop/about.html')

def best_collection(request):
   
    products = Product.objects.filter(best_collection=True)
    return render(request, 'shop/best_collection.html', {'products': products})
