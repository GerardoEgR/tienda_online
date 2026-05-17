from django.contrib import admin
from .models import Product, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Administra las categorías de los productos en el panel admin"""
    list_display = ['id', 'name', 'description', 'created_at']
    search_fields = ['name', 'description'] # Barra de búsqueda por nombre y descripción


    @admin.register(Product)
    class ProductAdmin(admin.ModelAdmin):
        """Administra los productos en el panel admin"""
        list_display = ['id', 'name', 'category', 'price', 'stock', 'is_active', 'created_at']
        list_filter = ['is_active', 'category']
        search_fields = ['name', 'description']
        list_editable = ['is_active', 'stock'] # Permite editar directamente desde la lista
        ordering = ['id']

