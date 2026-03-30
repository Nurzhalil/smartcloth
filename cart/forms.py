# cart/forms.py
from django import forms

class OrderForm(forms.Form):
    full_name = forms.CharField(max_length=100)
    email = forms.EmailField()
    address = forms.CharField(max_length=200)
    phone = forms.CharField(max_length=20)
    # Добавьте дополнительные поля для транзакции
    credit_card_number = forms.CharField(max_length=16)
    expiration_date = forms.DateField()
    cvv = forms.CharField(max_length=4)


class CartForm(forms.Form):
    product_id = forms.IntegerField()
    quantity = forms.IntegerField(min_value=1)