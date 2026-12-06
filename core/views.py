from django.contrib import messages
from django.shortcuts import render, redirect
from django.utils import timezone
from django.views.decorators.http import require_POST
from .models import Plan, Entrenador, Clase, Contacto, Producto
from .imagenes import asignar_imagen_estatica

DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

def inicio(request):
    productos = asignar_imagen_estatica(Producto.objects.filter(activo=True, destacado=True)[:4])
    return render(request, "core/inicio.html", {"planes": Plan.objects.filter(activo=True)[:3], "productos": productos, "entrenadores": Entrenador.objects.all()[:3]})

def nosotros(request): return render(request, "core/nosotros.html")
def planes(request): return render(request, "core/planes.html", {"planes": Plan.objects.filter(activo=True)})
def entrenadores(request): return render(request, "core/entrenadores.html", {"entrenadores": Entrenador.objects.all()})
def clases(request):
    filas = []
    for clase in Clase.objects.all():
        clase.nombre_entrenador = next((e.nombre for e in Entrenador.objects.all() if e.pk == clase.entrenador), "Entrenador")
        filas.append(clase)
    filas.sort(key=lambda c: (DIAS.index(c.dia) if c.dia in DIAS else 7, c.hora_inicio))
    return render(request, "core/clases.html", {"clases": filas})

def contacto(request):
    if request.method == "POST":
        nombre, email, mensaje = (request.POST.get(k, "").strip() for k in ("nombre", "email", "mensaje"))
        if nombre and email and mensaje:
            Contacto.objects.create(nombre=nombre, email=email, mensaje=mensaje, fecha=timezone.now())
            messages.success(request, "¡Gracias! Recibimos tu mensaje y te contactaremos pronto.")
            return redirect("core:contacto")
        messages.error(request, "Completa todos los campos para enviar tu mensaje.")
    return render(request, "core/contacto.html")
