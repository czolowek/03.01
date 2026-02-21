from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Product, Basket

def home(request):
    products = Product.objects.all()
    return render(request, 'index.html', {'products': products})

@login_required
def add_to_basket(request, product_id):
    product = Product.objects.get(id=product_id)
    item, created = Basket.objects.get_or_create(user=request.user, product=product)
    if not created:
        item.count += 1
        item.save()
    return redirect('/')

@login_required
def basket_minus(request, product_id):
    item = Basket.objects.get(user=request.user, product_id=product_id)
    if item.count > 1:
        item.count -= 1
        item.save()
    else:
        item.delete()
    return redirect('/basket')

@login_required
def basket_plus(request, product_id):
    item = Basket.objects.get(user=request.user, product_id=product_id)
    item.count += 1
    item.save()
    return redirect('/basket')

@login_required
def my_basket(request):
    items = Basket.objects.filter(user=request.user)
    return render(request, 'basket.html', {'items': items})
