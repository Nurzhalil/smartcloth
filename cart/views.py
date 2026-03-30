# views.py
# views.py
from django.views import View
from django.shortcuts import render, redirect
from django.contrib import messages
from .cart import Cart

class CartView(View):
    template_name = 'cart/cart.html'

    def get(self, request, *args, **kwargs):
        cart = Cart(request)
        cart_items, cart_total = cart.get_cart_items()

        context = {
            'cart_items': cart_items,
            'cart_total': cart_total,
        }

        return render(request, self.template_name, context)

    def post(self, request, *args, **kwargs):
        try:
            if 'remove_product_id' in request.POST:
                product_id = request.POST['remove_product_id']
                cart = Cart(request)
                cart.remove_product(product_id)
                messages.success(request, 'Товар успешно удален из корзины!')
            elif 'increase_product_id' in request.POST:
                product_id = request.POST['increase_product_id']
                cart = Cart(request)
                cart.add_product(product_id, 1)
                messages.success(request, 'Количество товара увеличено на 1!')
            elif 'reduce_product_id' in request.POST:
                product_id = request.POST['reduce_product_id']
                cart = Cart(request)
                cart.reduce_product_quantity(product_id)
                messages.success(request, 'Количество товара уменьшено на 1!')
            elif 'product_id' in request.POST:
                product_id = request.POST['product_id']
                quantity = int(request.POST.get('quantity', 1))
                cart = Cart(request)
                cart.add_product(product_id, quantity)
                messages.success(request, 'Товар добавлен в корзину!')
            else:
                messages.error(request, 'Неверный запрос.')

            return redirect('cart')

        except ValueError as e:
            messages.error(request, f'Неверное количество: {e}')
            return redirect('cart')
        except Exception as e:
            messages.error(request, f'Произошла ошибка: {e}')
            return redirect('cart')
