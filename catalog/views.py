from pyexpat.errors import messages

from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from .forms import CommentForm

from .models import Product,Comment
from django.views import generic

def product_list(request):
    if request.method == 'GET':
        products = Product.objects.all()
        return render(request,'catalog/product.html',{'products': products})

def product_detail(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    comments = product.comments.all()

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.product = product
            comment.save()
            return redirect('product_detail', product_id=product_id)
    else:
        form = CommentForm()

    return render(request, 'catalog/product_detail.html', {'product': product, 'comments': comments, 'form': form})



def search(request):
    query = request.GET.get('q')

    if query:
        results = Product.objects.filter(name__icontains=query)
    else:
        results = None

    context = {'results': results, 'query': query}
    return render(request, 'catalog/product.html', context)

