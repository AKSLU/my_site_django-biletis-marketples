from django.shortcuts import render
from .models import Product

def index(request):
    selected_category = request.GET.get('category', '')

    if selected_category:
        products = Product.objects.filter(category=selected_category)
    else:
        products = Product.objects.all()

    return render(request, 'marketplace.html', {
        'selected_category': selected_category,
        'products': products,
    })
