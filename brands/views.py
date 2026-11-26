from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from rest_framework import generics
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from brands.models import Brand
from brands.forms import BrandModelForm
from brands.serializers import BrandSerializer

#ListView de Brands:

class BrandListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Brand
    template_name = 'brand_list.html'
    context_object_name = 'brands'
    paginate_by = 6
    permission_required = 'brands.view_brand'

    def get_queryset(self):
        brands = super().get_queryset()
        search = self.request.GET.get('search')
        
        if search:
            brands = brands.filter(name__icontains=search)
        return brands


#DetailView de Brands:
class BrandDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Brand
    template_name = 'brand_detail.html'
    permission_required = 'brands.view_brand'


#CreateView de Brands:
class BrandCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Brand
    form_class = BrandModelForm
    template_name = 'brand_create.html'
    success_url = reverse_lazy('brands_list')
    permission_required = 'brands.add_brand'


#UpdateView de Brands:
class BrandUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Brand
    form_class = BrandModelForm
    template_name = 'brand_update.html'
    permission_required = 'brands.change_brand'

    def get_success_url(self):
        return reverse_lazy('brands_detail', kwargs={'pk': self.object.pk})


#DeleteView de Brands:
class BrandDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Brand
    template_name = 'brand_delete.html'
    success_url = reverse_lazy('brands_list')
    permission_required = 'brands.delete_brand'

        

#------------------------------------------------------------------------------------------------------------------------

# Views da API de brands

class BrandListCreateAPIView(generics.ListCreateAPIView):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    
    


class BrandRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer