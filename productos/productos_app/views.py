from django.shortcuts import render
from .models import Producto

# Create your views here.
def products(request):
    products = Producto.objects.all()
    return render(request, "products/products.html", {"products": products})