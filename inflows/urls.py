from django.urls import path
from . import views

urlpatterns = [

    path('inflows/list/', views.InflowListView.as_view() , name='inflows_list'),
    path('inflows/create/', views.InflowCreateView.as_view() , name='inflows_create'),
    path('inflows/<int:pk>/detail/', views.InflowDetailView.as_view() , name='inflows_detail'),




   #ROTA DA API DE INFLOWS:
    path('api/v1/inflows/', views.InflowListCreateAPIView.as_view(), name= 'Inflow-list-create-api-view'),

    path('api/v1/inflows/<int:pk>/', views.InflowRetrieveUpdateDestroyAPIView.as_view(), name='inflow-retrieve-update-destroy-api-view '),
   
]