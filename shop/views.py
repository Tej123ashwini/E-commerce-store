from decimal import Decimal
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Product, Order, OrderItem
from .forms import RegisterForm


def product_list(request):
    products = Product.objects.all()
    return render(request, 'shop/product_list.html', {'products': products})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'shop/product_detail.html', {'product': product})


def _get_cart(request):
    return request.session.setdefault('cart', {})


def cart_view(request):
    cart = _get_cart(request)
    items = []
    total = Decimal('0')
    for pid, qty in cart.items():
        try:
            product = Product.objects.get(pk=pid)
        except Product.DoesNotExist:
            continue
        subtotal = product.price * int(qty)
        items.append({'product': product, 'quantity': int(qty), 'subtotal': subtotal})
        total += subtotal
    return render(request, 'shop/cart.html', {'items': items, 'total': total})


def cart_add(request, pk):
    cart = _get_cart(request)
    qty = int(request.POST.get('quantity', 1))
    cart[str(pk)] = cart.get(str(pk), 0) + qty
    request.session['cart'] = cart
    messages.success(request, 'Added to cart')
    return redirect('product_detail', pk=pk)


def cart_remove(request, pk):
    cart = _get_cart(request)
    cart.pop(str(pk), None)
    request.session['cart'] = cart
    return redirect('cart')


@login_required
def checkout(request):
    cart = _get_cart(request)
    if not cart:
        messages.info(request, 'Cart is empty')
        return redirect('product_list')

    items = []
    total = Decimal('0')
    for pid, qty in cart.items():
        product = get_object_or_404(Product, pk=pid)
        subtotal = product.price * int(qty)
        items.append((product, int(qty), subtotal))
        total += subtotal

    if request.method == 'POST':
        order = Order.objects.create(user=request.user, total=total)
        for product, qty, subtotal in items:
            OrderItem.objects.create(order=order, product=product, quantity=qty, price=product.price)
        request.session['cart'] = {}
        messages.success(request, 'Order placed successfully')
        return render(request, 'shop/checkout.html', {'order': order})

    return render(request, 'shop/checkout.html', {'items': items, 'total': total})


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})
