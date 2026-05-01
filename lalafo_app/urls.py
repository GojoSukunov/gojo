from django.urls import path
from .views import (CategoryListView, ProductListView, ProductDetailView, ProductCreateView,
                    ProductUpdateView,ProductDeleteView)

urlpatterns=[
    path('category/',CategoryListView.as_view(),name='category-list'),
    path('product/',ProductListView.as_view(),name='product-list'),
    path('product/<int:pk>/',ProductDetailView.as_view(),name='product-detail'),
    path('product_form/',ProductCreateView.as_view(),name='product-form'),
    path('update_name/<int:pk>/',ProductUpdateView.as_view(),name='product-update'),
    path('product_delete/<int:pk>/',ProductDeleteView.as_view(),name='product-delete')
]