from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView,DeleteView,UpdateView
from .form import ProductForm
from .models import Category,Product



class CategoryListView(ListView):
    queryset = Category.objects.all()
    context_object_name = 'category'
    template_name = 'category_list.html'

class ProductListView(ListView):
    queryset = Product.objects.all()
    context_object_name = 'product'
    template_name = 'product_list.html'

class ProductDetailView(DetailView):
    queryset = Product.objects.all()
    context_object_name = 'product'
    template_name='product_detail.html'

class ProductCreateView(CreateView):
    form_class=ProductForm
    template_name ='product_form.html'
    success_url = reverse_lazy('product-list')

class ProductDeleteView(DeleteView):
    queryset = Product.objects.all()
    context_object_name = 'product'
    template_name = 'product_delete.html'
    success_url = reverse_lazy('product-list')

class ProductUpdateView(UpdateView):
    queryset = Product.objects.all()
    form_class=ProductForm
    template_name = 'update_name.html'
    success_url = reverse_lazy('product-list')




