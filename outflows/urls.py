from django.urls import path
from . import views

urlpatterns = [

    path('outflows/list/', views.OutflowListView.as_view() , name='outflows_list'),
    path('outflows/create/', views.OutflowCreateView.as_view() , name='outflows_create'),
    path('outflows/<int:pk>/detail/', views.OutflowDetailView.as_view() , name='outflows_detail'),



    #ROTA DA API DE INFLOWS:
    path('api/v1/outflows/', views.OutflowListCreateAPIView.as_view(), name= 'outflow-list-create-api-view'),
    
    path('api/v1/outflows/<int:pk>/', views.OutflowRetrieveUpdateDestroyAPIView.as_view(), name='outflow-retrieve-update-destroy-api-view '),
       
    ]
   
