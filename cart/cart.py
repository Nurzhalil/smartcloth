# cart.py
from django.shortcuts import get_object_or_404
from catalog.models import Product

class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart', {})
        self.cart = cart

    def add_product(self, product_id, quantity):
        product = get_object_or_404(Product, pk=product_id)
        if product_id in self.cart:
            self.cart[product_id] += quantity
        else:
            self.cart[product_id] = quantity
        self.save()

    def remove_product(self, product_id):
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def reduce_product_quantity(self, product_id):
        if product_id in self.cart:
            if self.cart[product_id] > 1:
                self.cart[product_id] -= 1
            else:
                del self.cart[product_id]
            self.save()

    def get_cart_items(self):
        cart_items = []
        cart_total = 0

        for product_id, quantity in self.cart.items():
            product = get_object_or_404(Product, pk=product_id)
            total_price = quantity * product.price
            cart_total += total_price

            cart_items.append({
                'product': product,
                'quantity': quantity,
                'total_price': total_price,
            })

        return cart_items, cart_total

    def save(self):
        self.session['cart'] = self.cart
        self.session.modified = True
