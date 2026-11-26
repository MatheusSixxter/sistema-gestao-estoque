from django.views.generic import ListView, CreateView, DetailView
from rest_framework import generics
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from inflows.forms import InflowModelForm
from inflows.serializers import InflowSerializer
from inflows.models import Inflow

class InflowListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Inflow
    template_name = 'inflow_list.html'
    context_object_name = 'inflows'
    paginate_by = 10
    permission_required = 'inflows.view_inflow'
    

    def get_queryset(self):
        inflow = super().get_queryset()
        search = self.request.GET.get('search')

        if search:
            inflow = inflow.filter(product__title__icontains=search)
        return inflow





    
class InflowDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Inflow
    template_name = 'inflow_detail.html'
    permission_required = 'inflows.view_inflow'

 




class InflowCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Inflow
    template_name = 'inflow_create.html'
    form_class = InflowModelForm
    success_url = reverse_lazy('inflows_list')
    permission_required = 'inflows.add_inflow'
   


#------------------------------------------------------------------------------------------------------------------------

#VIEW DA API DE INFLOWS:

class InflowListCreateAPIView(generics.ListCreateAPIView):
    queryset = Inflow.objects.all()
    serializer_class = InflowSerializer


class InflowRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Inflow.objects.all()
    serializer_class = InflowSerializer
    


