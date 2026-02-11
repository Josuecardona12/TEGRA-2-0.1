from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import OrdenProduccion


# =========================
# DASHBOARD ERP
# =========================
@login_required
def dashboard(request):

    total_ordenes = OrdenProduccion.objects.count()
    pendientes = OrdenProduccion.objects.filter(estado="Pendiente").count()
    proceso = OrdenProduccion.objects.filter(estado="Proceso").count()
    terminadas = OrdenProduccion.objects.filter(estado="Terminado").count()

    ordenes_recientes = OrdenProduccion.objects.all().order_by("-id")[:5]

    context = {
        "total_ordenes": total_ordenes,
        "pendientes": pendientes,
        "proceso": proceso,
        "terminadas": terminadas,
        "ordenes_recientes": ordenes_recientes
    }

    return render(request, "dashboard.html", context)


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
