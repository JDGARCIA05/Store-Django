from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, DeleteView, UpdateView
from .models import Product
from django.urls import reverse_lazy

class ProductListView(ListView):
    model = Product
    template_name = "products/list.html"
    context_object_name = "products"
    paginate_by = 5 

class ProductDetailView(DetailView):
    model = Product
    template_name = "products/detail.html"
    context_object_name = "product"

class ProductCreateView(CreateView):
    model = Product
    template_name = "products/create.html"
    fields = ["name", "description", "price", "stock"]
    success_url = reverse_lazy("lista_productos")
    
class ProductDeleteView(DeleteView):
    model = Product
    template_name = "products/delete.html"
    success_url = reverse_lazy("lista_productos")

class ProductUpdateView(UpdateView):
    model = Product
    template_name = "products/update.html"
    fields = ["name", "description", "price", "stock"]
    success_url = reverse_lazy("lista_productos")
