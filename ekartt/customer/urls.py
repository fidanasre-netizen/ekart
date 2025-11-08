from django.urls import path
from .views import *


urlpatterns=[
    path('customer/', CustomerhomeView.as_view(), name='customer'),
    path('productdetails/<int:id>',ProductDetailsView.as_view(),name="product"),
    path('addtocart/<int:id>/', AddToCartView.as_view(), name='addtocart'),
    path('cartlist',CartListView.as_view(),name='cartlist'),
    path('remove-from-cart/<int:pk>/', RemoveFromCartView.as_view(), name='remove-from-cart'),
    path('cart-increase/<int:pk>/', CartIncreaseView.as_view(), name='cart-increase'),
    path('cart-decrease/<int:pk>/', CartDecreaseView.as_view(), name='cart-decrease'),
    path('search/', ProductSearchView.as_view(), name='search'),

]