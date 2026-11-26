from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from rest_framework import generics
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from suppliers.models import Supplier
from suppliers.forms import SupplierModelForm
from suppliers.serializers import SupplierSerializer



class SupplierListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Supplier
    template_name = 'supplier_list.html'
    context_object_name = 'suppliers'
    paginate_by = 6
    permission_required = 'suppliers.view_supplier'

    def get_queryset(self):
        supplier = super().get_queryset()
        search = self.request.GET.get('search')

        if search:
            supplier = supplier.filter(name__icontains=search)
        return supplier
        




class SupplierDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Supplier
    template_name = 'supplier_detail.html'
    permission_required = 'suppliers.view_supplier'






class SupplierCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Supplier
    template_name = 'supplier_create.html'
    form_class = SupplierModelForm
    success_url = reverse_lazy('suppliers_list')
    permission_required = 'suppliers.add_supplier'





class SupplierUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Supplier
    template_name = 'supplier_update.html'
    form_class = SupplierModelForm
    permission_required = 'suppliers.change_supplier'

    def get_success_url(self):
        return reverse_lazy('suppliers_detail', kwargs={'pk': self.object.pk})
    



class SupplierDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Supplier
    template_name = 'supplier_delete.html'
    success_url = reverse_lazy('suppliers_list')
    permission_required = 'suppliers.delete_supplier'





#------------------------------------------------------------------------------------------------------------------------

class SupplierListCreateAPIView(generics.ListCreateAPIView):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer



class SupplierRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer