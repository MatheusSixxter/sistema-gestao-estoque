from django.urls import path
from . import views

urlpatterns = [

    path('products/list/', views.ProductListView.as_view() , name='products_list'),
    path('products/create/', views.ProductCreateView.as_view() , name='products_create'),
    path('products/<int:pk>/detail/', views.ProductDetailView.as_view() , name='products_detail'),
    path('products/<int:pk>/update/', views.ProductUpdateView.as_view() , name='products_update'),
    path('products/<int:pk>/delete/',  views.ProductDeleteView.as_view() , name='products_delete'),


    #ROTA da API de Products
    path('api/v1/products/', views.ProductListCreateAPIView.as_view(), name= 'product-list-create-api-view'),
        
    path('api/v1/products/<int:pk>/', views.ProductRetrieveUpdateDestroyAPIView.as_view(), name='product-retrieve-update-destroy-api-view '),



]