from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    #Pagina principal de Dashboard
    path('', include('dashboards.urls')),

    #CRUDS do sistema
    path('', include('brands.urls')),
    path('', include('categories.urls')),
    path('', include('suppliers.urls')),
    path('', include('inflows.urls')),
    path('', include('outflows.urls')),
    path('', include('products.urls')),

    #Login, logout e registro do sistema.
    path('', include('accounts.urls')),

    #Autenticação da API.
    path('api/v1/', include('authentication.urls')),

]
