# views.py
from django.shortcuts import render, redirect
from .forms import OrderForm
from .models import Order, OrderItem
from cart.cart import Cart


def create_order(request):
    cart = Cart(request)

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                full_name=form.cleaned_data['full_name'],
                email=form.cleaned_data['email'],
                address=form.cleaned_data['address']
            )

            for item in cart.cart.values():
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    quantity=item['quantity']
                )

            cart.clear()
            return render(request, 'order/success.html', {'order': order})
    else:
        form = OrderForm()

    return render(request, 'order/create_order.html', {'form': form, 'cart': cart})

