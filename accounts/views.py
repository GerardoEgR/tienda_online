from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.shortcuts import render, redirect


def register_view(request):
    """
    Vista para el registro de nuevos usuarios en el sistema.
    Procesa el formulario UserCreationForm, valída los datos, crea el usuario,
    inicia sesión automáticamente y redirige a la página principal con mensaje de éxito.
    Maneja tanto peticiones GET (mostrar formulario) como POST (procesar registro).
    """

    if request.method == 'POST':

        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(
                request,
                f'¡{user.username} Tu cuenta fue creada exitosamente!'
            )
            return redirect('accounts:login')
    else:
        form = UserCreationForm()
    template = 'accounts/pages/register.html'
    context = {'form': form}
    return render(request, template, context)



def login_view(request):
    """Vista para el login de usuarios, maneja autenticación, validación del formulario y creación de sesión"""
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'¡Bienvenido, {user.username}!')
            return redirect('products:product_list')
    else:
        form = AuthenticationForm()
    template = 'accounts/pages/login.html'
    context = {'form': form}
    return render(request, template, context)


def logout_view(request):
    """Vista para el cierre de sesión"""
    logout(request)
    messages.success(request, 'Sesión cerrada correctamente.')
    return redirect('accounts:login')
