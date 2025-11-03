from django.shortcuts import render, get_object_or_404
from .models import Product, Order
from .forms import OrderForm

def home(request):
    products = Product.objects.filter(best_collection=False)
    query = request.GET.get('q')
    category = request.GET.get('category')

    if query:
        products = products.filter(name__icontains=query)
    if category:
        products = products.filter(category=category)

    return render(request, 'shop/home.html', {'products': products})

def about(request):
    return render(request, 'shop/about.html')

def best_collection(request):
    products = Product.objects.filter(best_collection=True)
    query = request.GET.get('q')
    category = request.GET.get('category')

    if query:
        products = products.filter(name__icontains=query)
    if category:
        products = products.filter(category=category)

    return render(request, 'shop/best_collection.html', {'products': products})

def place_order(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.product = product
            order.save()
            return render(request, 'shop/order_success.html', {'order': order})
    else:
        form = OrderForm()

    return render(request, 'shop/place_order.html', {'form': form, 'product': product})
