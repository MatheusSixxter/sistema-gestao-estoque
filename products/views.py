from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from rest_framework import generics
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from products.models import Product
from products.forms import ProductModelForm
from products.serializers import ProductSerializer
from brands.models import Brand
from categories.models import Category
from dashboards import metrics


class ProductListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Product
    template_name = 'product_list.html'
    context_object_name = 'products'
    paginate_by = 10
    permission_required = 'products.view_product'
    

    def get_queryset(self):
        queryset = super().get_queryset()

        title = self.request.GET.get('title')
        category = self.request.GET.get('category')
        brand = self.request.GET.get('brand')
        serie_number = self.request.GET.get('serie_number')

        if title:
            queryset = queryset.filter(title__icontains=title)

        if serie_number:
            queryset = queryset.filter(serie_number__icontains=serie_number)

        if category:
            queryset = queryset.filter(category_id=category)

        if brand:
            queryset = queryset.filter(brand_id=brand)
         
        return queryset


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['product_metrics'] = metrics.get_product_metrics()  #Métrica calculada de produtos para mostrar.
        context['categories'] = Category.objects.all() #categories é o context name de Category
        context['brands'] = Brand.objects.all() #Mesma coisa de cima

        return context



class ProductDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Product
    template_name = 'product_detail.html'
    permission_required = 'products.view_product'




class ProductCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Product
    template_name = 'product_create.html'
    form_class = ProductModelForm
    success_url = reverse_lazy ('products_list')
    permission_required = 'products.add_product'




class ProductUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Product
    template_name = 'product_update.html'
    form_class = ProductModelForm
    permission_required = 'products.change_product'

    def get_success_url(self):
        return reverse_lazy('products_detail', kwargs={'pk': self.object.pk})
        




class ProductDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Product
    template_name = 'product_delete.html'
    success_url = reverse_lazy('products_list')
    permission_required = 'products.delete_product'





#------------------------------------------------------------------------------------------------------------------------


class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class =  ProductSerializer


class ProductRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class =  ProductSerializer