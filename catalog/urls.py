from django.urls import path
from .views import product_list,product_detail, search


urlpatterns = [
    path('product',product_list,name='product'),
    path('product/<int:product_id>/',product_detail,name='product_detail'),
    path('product',product_list,name='product'),
    path('search', search ,name='search'),
]