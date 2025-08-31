from django.shortcuts import render
from .models import Product

def product_list(request):
    all_products = Product.objects.all()
    filtered = Product.objects.filter(price=100)
    ordered = Product.objects.order_by('-price')
    excluded = Product.objects.exclude(price=50)
    contains_o = Product.objects.filter(name__contains="o")
    in_prices = Product.objects.filter(price__in=[100, 200, 1000])
    ranged = Product.objects.filter(price__range=(100, 500))

    return render(request, "products/list.html", {
        "all_products": all_products,
        "filtered": filtered,
        "ordered": ordered,
        "excluded": excluded,
        "contains_o": contains_o,
        "in_prices": in_prices,
        "ranged": ranged
    })
