from django import forms
from .models import Producto, Proveedor, Cliente

def _bs_form(form):
    for f in form.fields.values():
        css = 'form-control'
        if isinstance(f.widget, (forms.CheckboxInput, forms.RadioSelect)):
            css = 'form-check-input'
        f.widget.attrs.update({'class': css})
    return form

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = '__all__'
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw); _bs_form(self)

class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = '__all__'
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw); _bs_form(self)

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = '__all__'
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw); _bs_form(self)
