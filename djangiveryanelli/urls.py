from django.urls import path
from . import views

urlpatterns = [
    # Productos
    path('productos/', views.ProductoList.as_view(), name='productos_lista'),
    path('productos/nuevo/', views.ProductoCreate.as_view(), name='productos_crear'),
    path('productos/<int:pk>/editar/', views.ProductoUpdate.as_view(), name='productos_editar'),
    path('productos/<int:pk>/borrar/', views.ProductoDelete.as_view(), name='productos_borrar'),

    # Proveedores
    path('proveedores/', views.ProveedorList.as_view(), name='proveedores_lista'),
    path('proveedores/nuevo/', views.ProveedorCreate.as_view(), name='proveedores_crear'),
    path('proveedores/<int:pk>/editar/', views.ProveedorUpdate.as_view(), name='proveedores_editar'),
    path('proveedores/<int:pk>/borrar/', views.ProveedorDelete.as_view(), name='proveedores_borrar'),

    # Clientes
    path('clientes/', views.ClienteList.as_view(), name='clientes_lista'),
    path('clientes/nuevo/', views.ClienteCreate.as_view(), name='clientes_crear'),
    path('clientes/<int:pk>/editar/', views.ClienteUpdate.as_view(), name='clientes_editar'),
    path('clientes/<int:pk>/borrar/', views.ClienteDelete.as_view(), name='clientes_borrar'),
]
