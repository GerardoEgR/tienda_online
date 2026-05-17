from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import CartItem
from products.models import Product

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    item, created = CartItem.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        item.quantity += 1
        item.save()
        messages.success(request, 'El producto se ha actualizado en el carrito.')
    else:
        messages.success(request, 'El producto se ha agregado al carrito.')

    return redirect('cart:view_cart')


@login_required
def view_cart(request):
    items = CartItem.objects.filter(user=request.user).select_related('product')
    total = sum(item.subtotal() for item in items)

    return render(request,'cart/pages/cart.html',{
        'items':items,
        'total':total
    })


@login_required
@require_POST
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, user=request.user)
    product_name = item.product.name
    item.delete()
    messages.success(request, f'"{product_name}" eliminado del carrito.')
    return redirect('cart:view_cart')


@login_required
@require_POST
def update_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, user=request.user)
    quantity = int(request.POST.get('quantity', 1))

    if quantity < 1:
        # Si mandan 0 o negativo, se elimina el ítem
        item.delete()
        messages.info(request, f'"{item.product.name}" eliminado del carrito.')
    else:
        item.quantity = quantity
        item.save()
        messages.success(request, 'Cantidad actualizada.')

    return redirect('cart:view_cart')


@login_required
@require_POST
def clear_cart(request):
    CartItem.objects.filter(user=request.user).delete()
    messages.success(request, 'Carrito vaciado correctamente.')
    return redirect('cart:view_cart')