from django.core.validators import MinValueValidator
from django.db import models

class Category(models.Model):
    """Modelo de categoria"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering = ['id'] # Ordena por ID

    def __str__(self):
        return self.name # Define como se muestra el objeto


class Product(models.Model):
    """Modelo de producto"""
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name='Categoria')
    name = models.CharField(max_length=100, verbose_name='Nombre')
    description = models.TextField(verbose_name='Descripción')
    price = models.IntegerField(validators=[MinValueValidator(1)], verbose_name='Precio')
    stock = models.IntegerField(default=0, verbose_name='Stock')
    is_active = models.BooleanField(default=True, verbose_name='Activo')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de creación')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Última actualización')

    class Meta:
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'
        ordering = ['id'] # Ordena por ID

    def __str__(self):
        return self.name
