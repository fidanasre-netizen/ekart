from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView, TemplateView, DeleteView
from django.urls import reverse_lazy
from account.models import Product
from django.contrib import messages
from .models import Cart

# Customer Home Page: List all products
class CustomerhomeView(ListView):
    template_name="customerhome.html"
    queryset = Product.objects.all()
    context_object_name="data"

# Product Details Page
class ProductDetailsView(DetailView):
    template_name="product.html"
    queryset=Product.objects.all()
    pk_url_kwarg="id"
    context_object_name="data"


class AddToCartView(View):
    def get(self, request, **kwargs):
        pid = kwargs.get('id')
        product = Product.objects.get(id=pid)
        user = request.user

        # Get the cart item if it exists, else create a new one with quantity=1
        cart, created = Cart.objects.get_or_create(
            product=product,
            user=user,
            defaults={'quantity': 1}
        )

        if not created:
            # If the item already exists, increase the quantity
            cart.quantity += 1
            cart.save()
            messages.info(request, "Product quantity increased in cart")
        else:
            messages.success(request, "Product added to cart!")

        return redirect('customer')

        


class CartListView(ListView):
    template_name = "cartlist.html"
    queryset = Cart.objects.all()
    context_object_name = "cartitems"

    def get_queryset(self):
        qs = self.queryset.filter(user=self.request.user)
        return qs
class ProductSearchView(ListView):
    model = Product
    template_name = 'search_results.html'  # Template to display results
    context_object_name = 'results'

    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return Product.objects.filter(title__icontains=query)  # Adjust field as needed
        return Product.objects.none() 
    
class RemoveFromCartView(View):
    def get(self, request, pk):
        try:
            cart_item = Cart.objects.get(pk=pk, user=request.user)
            cart_item.delete()
            messages.success(request, "Item removed from cart.")
        except Cart.DoesNotExist:
            messages.warning(request, "Item not found in your cart.")
        return redirect('cartlist')
class CartIncreaseView(View):
    def get(self, request, pk):
        item = Cart.objects.get(pk=pk, user=request.user)
        item.quantity += 1
        item.save()
        return redirect('cartlist')

# Decrease quantity
class CartDecreaseView(View):
    def get(self, request, pk):
        item = Cart.objects.get(pk=pk, user=request.user)
        if item.quantity > 1:
            item.quantity -= 1
            item.save()
        else:
            item.delete()
            messages.info(request, "Item removed from cart because quantity reached 0.")
        return redirect('cartlist')
