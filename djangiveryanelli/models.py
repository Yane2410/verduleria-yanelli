from django.db import models

class Proveedor(models.Model):
    nombre=models.CharField(max_length=150)
    correo=models.EmailField(blank=True)
    telefono=models.CharField(max_length=30, blank=True)
    direccion=models.CharField(max_length=200, blank=True)
    ciudad=models.CharField(max_length=100, blank=True)
    pais=models.CharField(max_length=100, blank=True)
    def __str__(self): return self.nombre

class Producto(models.Model):
    CATEGORIA=[('fruta','Fruta'),('verdura','Verdura'),('otro','Otro')]
    ESTADO=[('activo','Activo'),('inactivo','Inactivo')]
    nombre=models.CharField(max_length=150)
    descripcion=models.TextField(blank=True)
    precio=models.DecimalField(max_digits=10, decimal_places=2)
    stock=models.PositiveIntegerField(default=0)
    categoria=models.CharField(max_length=20, choices=CATEGORIA)
    estado=models.CharField(max_length=10, choices=ESTADO, default='activo')
    observaciones=models.TextField(blank=True)
    proveedor=models.ForeignKey(Proveedor, on_delete=models.PROTECT, related_name='productos')
    def __str__(self): return self.nombre

class Cliente(models.Model):
    TIPO=[('minorista','Minorista'),('mayorista','Mayorista'),('frecuente','Frecuente')]
    GENERO=[('F','Femenino'),('M','Masculino'),('O','Otro')]
    idcliente=models.CharField('ID Cliente', max_length=20, unique=True)
    nombre_cliente=models.CharField(max_length=150)
    correo=models.EmailField()
    telefono=models.CharField(max_length=30, blank=True)
    direccion=models.CharField(max_length=200, blank=True)
    ciudad=models.CharField(max_length=100, blank=True)
    pais=models.CharField(max_length=100, blank=True)
    fecha_registro=models.DateField(auto_now_add=True)
    tipo_cliente=models.CharField(max_length=20, choices=TIPO, default='minorista')
    preferencias=models.TextField(blank=True)
    fecha_nacimiento=models.DateField(null=True, blank=True)
    genero=models.CharField(max_length=1, choices=GENERO, blank=True)
    def __str__(self): return f"{self.idcliente} - {self.nombre_cliente}"
