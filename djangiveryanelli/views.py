from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView
from .models import Producto, Proveedor, Cliente
from .forms import ProductoForm, ProveedorForm, ClienteForm


# Home
class HomeView(TemplateView):
    template_name = 'home.html'


# =======================
# Productos
# =======================
class ProductoList(ListView):
    model = Producto
    template_name = 'productos/lista.html'
    context_object_name = 'items'

    def get_queryset(self):
        qs = super().get_queryset().select_related('proveedor').order_by('nombre')
        q = self.request.GET.get('q')
        if q:
            from django.db.models import Q
            qs = qs.filter(Q(nombre__icontains=q) | Q(categoria__icontains=q))
        return qs


class ProductoCreate(SuccessMessageMixin, CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'productos/form.html'
    success_url = reverse_lazy('productos_lista')
    success_message = "Producto creado correctamente."


class ProductoUpdate(SuccessMessageMixin, UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'productos/form.html'
    success_url = reverse_lazy('productos_lista')
    success_message = "Producto actualizado correctamente."


class ProductoDelete(DeleteView):
    model = Producto
    template_name = 'productos/confirmar_borrar.html'
    success_url = reverse_lazy('productos_lista')
    def delete(self, request, *args, **kwargs):
        messages.success(request, "Producto eliminado correctamente.")
        return super().delete(request, *args, **kwargs)

# =======================
# Proveedores
# =======================
class ProveedorList(ListView):
    model = Proveedor
    template_name = 'proveedores/lista.html'
    context_object_name = 'items'

    def get_queryset(self):
        qs = super().get_queryset().order_by('nombre')
        q = self.request.GET.get('q')
        if q:
            from django.db.models import Q
            qs = qs.filter(
                Q(nombre__icontains=q) | Q(ciudad__icontains=q) | Q(pais__icontains=q)
            )
        return qs


class ProveedorCreate(SuccessMessageMixin, CreateView):
    model = Proveedor
    form_class = ProveedorForm
    template_name = 'proveedores/form.html'
    success_url = reverse_lazy('proveedores_lista')
    success_message = "Proveedor creado correctamente."


class ProveedorUpdate(SuccessMessageMixin, UpdateView):
    model = Proveedor
    form_class = ProveedorForm
    template_name = 'proveedores/form.html'
    success_url = reverse_lazy('proveedores_lista')
    success_message = "Proveedor actualizado correctamente."


class ProveedorDelete(DeleteView):
    model = Proveedor
    template_name = 'proveedores/confirmar_borrar.html'
    success_url = reverse_lazy('proveedores_lista')

    def delete(self, request, *args, **kwargs):
        messages.success(request, "Proveedor eliminado correctamente.")
        return super().delete(request, *args, **kwargs)


# =======================
# Clientes
# =======================
class ClienteList(ListView):
    model = Cliente
    template_name = 'clientes/lista.html'
    context_object_name = 'items'

    def get_queryset(self):
        qs = super().get_queryset().order_by('nombre_cliente')
        q = self.request.GET.get('q')
        if q:
            from django.db.models import Q
            qs = qs.filter(
                Q(idcliente__icontains=q) |
                Q(nombre_cliente__icontains=q) |
                Q(correo__icontains=q)
            )
        return qs


class ClienteCreate(SuccessMessageMixin, CreateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'clientes/form.html'
    success_url = reverse_lazy('clientes_lista')
    success_message = "Cliente creado correctamente."


class ClienteUpdate(SuccessMessageMixin, UpdateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'clientes/form.html'
    success_url = reverse_lazy('clientes_lista')
    success_message = "Cliente actualizado correctamente."


class ClienteDelete(DeleteView):
    model = Cliente
    template_name = 'clientes/confirmar_borrar.html'
    success_url = reverse_lazy('clientes_lista')

    def delete(self, request, *args, **kwargs):
        messages.success(request, "Cliente eliminado correctamente.")
        return super().delete(request, *args, **kwargs)

