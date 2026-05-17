from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Product
from .forms import ProductForm


def product_list(request):
    """Muestra la lista de todos los productos para administradores"""
    products = Product.objects.select_related('category').all() # Obtiene todos los productos con su categoría
    context = {
        'products': products,
        'total': products.count(), # Total de productos para mostrar en la vista
        'is_admin': request.user.is_staff
    }
    return render(request, 'products/pages/product_list.html', context)


def product_create(request):
    """Muestra el formulario para crear un producto"""
    if request.method == 'POST':
        form = ProductForm(request.POST)

        if form.is_valid():
            product =form.save()
            messages.success(request, f'El producto"{product.name}" fue creado exitosamente!')
            return redirect('products:product_list')
        else:
            messages.error(request, 'Ocurrio un error al crear el producto')

    else:
        form = ProductForm()

    return render(request, 'products/pages/product_form.html', {
        'form': form,
        'action': 'Crear',
        'title': 'Crear Producto',
    })


def product_update(request, pk):
    """Muestra el formulario para actualizar un producto"""
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product) #instance=product -> hace que el formulario actualice el producto

        if form.is_valid():
            product = form.save()
            messages.success(request, f'El producto "{product.name}" fue actualizado exitosamente!')
            return redirect('products:product_list')
        else:
            messages.error(request, 'Ocurrio un error al actualizar el producto')

    else:
        form = ProductForm(instance=product)

    return render(request, 'products/pages/product_form.html', {
        'form': form,
        'product': product,
        'action': 'Actualizar',
        'title': 'Actualizar Producto',
    })


def product_delete(request, pk):
    """Muestra el formulario para eliminar un producto"""
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        name = product.name
        product.delete()
        messages.success(request, f'El producto "{name}" fue eliminado exitosamente!')
        return redirect('products:product_list')
    else:
        return render(request, 'products/pages/product_confirm_delete.html', {'product': product})

