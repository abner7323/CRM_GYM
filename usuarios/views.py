from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

def registro(request):
    formulario = UserCreationForm(request.POST or None)
    if formulario.is_valid():
        usuario = formulario.save(); login(request, usuario)
        messages.success(request, "Tu cuenta está lista."); return redirect("usuarios:perfil")
    return render(request, "usuarios/registro.html", {"formulario": formulario})

def login_usuario(request):
    formulario = AuthenticationForm(request, data=request.POST or None)
    if formulario.is_valid():
        login(request, formulario.get_user())
        messages.success(request, "Bienvenido de nuevo.")
        destino = request.POST.get("next") or request.GET.get("next", "")
        if destino and url_has_allowed_host_and_scheme(
            destino,
            allowed_hosts={request.get_host()},
            require_https=request.is_secure(),
        ):
            return redirect(destino)
        return redirect("usuarios:perfil")
    return render(request, "usuarios/login.html", {"formulario": formulario})

@require_POST
def logout_usuario(request):
    logout(request); messages.info(request, "Sesión cerrada."); return redirect("core:inicio")

@login_required
def perfil(request): return render(request, "usuarios/perfil.html")
