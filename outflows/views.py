from django.views.generic import ListView, CreateView, DetailView
from rest_framework import generics
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from outflows.forms import OutflowModelForm
from outflows.serializers import OutFlowSerializer
from outflows.models import Outflow
from dashboards import metrics 

class OutflowListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Outflow
    template_name = 'outflow_list.html'
    context_object_name = 'outflows'
    paginate_by = 10
    permission_required = 'outflows.view_outflow'

    def get_queryset(self):
        outflow = super().get_queryset()
        search = self.request.GET.get('search')

        if search:
            outflow = outflow.filter(product__title__icontains=search)
        return outflow


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['sales_metrics'] = metrics.get_sales_metrics()
        return context



    
class OutflowDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Outflow
    template_name = 'outflow_detail.html'
    permission_required = 'outflows.view_outflow'

 



class OutflowCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Outflow
    template_name = 'outflow_create.html'
    form_class = OutflowModelForm
    success_url = reverse_lazy('outflows_list')
    permission_required = 'outflows.add_outflow'
   



#------------------------------------------------------------------------------------------------------------------------

#VIEWS DA API DE OUTFLOWS

class OutflowListCreateAPIView(generics.ListCreateAPIView):
    queryset = Outflow.objects.all()
    serializer_class = OutFlowSerializer


class OutflowRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Outflow.objects.all()
    serializer_class = OutFlowSerializer
    

