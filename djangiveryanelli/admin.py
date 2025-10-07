from django.contrib import admin
from .models import Producto, Proveedor, Cliente

@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ('nombre','correo','telefono','ciudad','pais')
    search_fields = ('nombre','ciudad','pais')

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('id','nombre','categoria','precio','stock','estado','proveedor')
    list_filter = ('categoria','estado')
    search_fields = ('nombre',)
    autocomplete_fields = ('proveedor',)

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('idcliente','nombre_cliente','tipo_cliente','correo','ciudad','pais','fecha_registro')
    list_filter = ('tipo_cliente','ciudad','pais')
    search_fields = ('idcliente','nombre_cliente','correo')
