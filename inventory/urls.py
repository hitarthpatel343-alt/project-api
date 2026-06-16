from django.urls import path
from .views import (
    api_home,
    ProductListCreateView,
    ProductDetailView
)

urlpatterns = [
    path('', api_home),

    path('products/', ProductListCreateView.as_view(),name='product-list'),

    path('products/<int:pk>/', ProductDetailView.as_view(), name='product-detail'),
]