from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import JsonResponse
from .models import OrdenProduccion


# =========================
# FUNCION SEMAFORO INDUSTRIAL
# =========================
def calcular_semaforo(pendientes, proceso):

    if pendientes > 10:
        return "Rojo"

    elif proceso > 5:
        return "Amarillo"

    return "Verde"


# =========================
# DASHBOARD ERP
# =========================
@login_required
def dashboard(request):

    total_ordenes = OrdenProduccion.objects.count()
    pendientes = OrdenProduccion.objects.filter(estado="Pendiente").count()
    proceso = OrdenProduccion.objects.filter(estado="Proceso").count()
    terminadas = OrdenProduccion.objects.filter(estado="Terminado").count()

    # Semaforo automatico
    semaforo = calcular_semaforo(pendientes, proceso)

    estados = (
        OrdenProduccion.objects
        .values("estado")
        .annotate(total=Count("id"))
    )

    labels = [e["estado"] for e in estados]
    datos = [e["total"] for e in estados]

    return render(request, "dashboard.html", {
        "total_ordenes": total_ordenes,
        "pendientes": pendientes,
        "proceso": proceso,
        "terminadas": terminadas,
        "labels": labels,
        "datos": datos,
        "semaforo": semaforo
    })


# =========================
# API DASHBOARD TIEMPO REAL
# =========================
@login_required
def api_dashboard(request):

    total = OrdenProduccion.objects.count()
    pendientes = OrdenProduccion.objects.filter(estado="Pendiente").count()
    proceso = OrdenProduccion.objects.filter(estado="Proceso").count()
    terminadas = OrdenProduccion.objects.filter(estado="Terminado").count()

    semaforo = calcular_semaforo(pendientes, proceso)

    ultima_orden = OrdenProduccion.objects.order_by("-id").first()

    data = {
        "produccion": total,
        "producto": ultima_orden.producto if ultima_orden else "Sin datos",
        "eficiencia": 95,
        "calidad": 97,
        "diseno": "Modelo Activo",
        "pendiente": pendientes,
        "proceso": proceso,
        "terminado": terminadas,
        "semaforo": semaforo,
        "nuevaOrden": True if ultima_orden else False
    }

    return JsonResponse(data)


# =========================
# LISTA ORDENES
# =========================
@login_required
def lista_ordenes(request):

    ordenes = OrdenProduccion.objects.all()

    return render(request, "produccion/lista_ordenes.html", {
        "ordenes": ordenes
    })


# =========================
# CREAR ORDEN
# =========================
@login_required
def crear_orden(request):

    if request.method == "POST":

        producto = request.POST.get("producto")
        cantidad = request.POST.get("cantidad")
        estado = request.POST.get("estado")

        OrdenProduccion.objects.create(
            producto=producto,
            cantidad=cantidad,
            estado=estado
        )

        return redirect("lista_ordenes")

    return render(request, "produccion/crear_orden.html")


# =========================
# EDITAR ORDEN
# =========================
@login_required
def editar_orden(request, id):

    orden = get_object_or_404(OrdenProduccion, id=id)

    if request.method == "POST":

        orden.producto = request.POST.get("producto")
        orden.cantidad = request.POST.get("cantidad")
        orden.estado = request.POST.get("estado")

        orden.save()

        return redirect("lista_ordenes")

    return render(request, "produccion/editar_orden.html", {
        "orden": orden
    })


# =========================
# ELIMINAR ORDEN
# =========================
@login_required
def eliminar_orden(request, id):

    orden = get_object_or_404(OrdenProduccion, id=id)
    orden.delete()

    return redirect("lista_ordenes")
