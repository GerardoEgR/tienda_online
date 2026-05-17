from django import forms
from products.models import Product, Category


class ProductForm(forms.ModelForm):
    """Formulario para crear y editar un producto"""
    class Meta:
        model = Product
        fields = ['category', 'name', 'description', 'price', 'stock', 'is_active']
        widgets = {
            'category': forms.Select(attrs={'class': 'form-select'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del producto'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Descripción del producto'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': 1, 'min': 1}),
            'stock': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean_price(self):
        """Valída que el precio sea mayor o igual a 1"""
        price = self.cleaned_data['price']
        if price is not None and price <= 0:
            raise forms.ValidationError('El precio debe ser mayor a 0')
        return price

    def clean_name(self):
        """Valída que el nombre no esté vacío (además de la validación automática)"""
        name = self.cleaned_data['name'].strip()
        if not name:
            raise forms.ValidationError('El nombre no puede estar vacío')
        return name



