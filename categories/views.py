from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from rest_framework import generics
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from categories.models import Category
from categories.forms import CategoryModelForm
from categories.serializers import CategorySerializer



class CategoryListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Category
    template_name = 'category_list.html'
    context_object_name = 'categories'
    paginate_by = 6
    permission_required = 'categories.view_category'

    def get_queryset(self):
        category = super().get_queryset()
        search = self.request.GET.get('search')

        if search:
            category = category.filter(name__icontains=search)
        return category
        


class CategoryDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Category
    template_name = 'category_detail.html'
    permission_required = 'categories.view_category'



class CategoryCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Category
    template_name = 'category_create.html'
    form_class = CategoryModelForm
    success_url = reverse_lazy('categories_list')
    permission_required = 'categories.add_category'
    



class CategoryUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Category
    template_name = 'category_update.html'
    form_class = CategoryModelForm
    permission_required = 'categories.change_category'

    def get_success_url(self):
        return reverse_lazy('categories_detail', kwargs={'pk': self.object.pk})
    

class CategoryDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Category
    template_name = 'category_delete.html'
    success_url = reverse_lazy('categories_list')
    permission_required = 'categories.delete_category'
    


#------------------------------------------------------------------------------------------------------------------------

#ROTA DA API DE Categories:

class CategoryListCreateAPIView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class CategoryRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer