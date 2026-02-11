from django.shortcuts import render
from django.http import JsonResponse
from produccion.models import OrdenProduccion


def dashboard(request):
    return render(request, "dashboard.html")


def dashboard_data(request):

    data = {
        "total": OrdenProduccion.objects.count(),
        "pendientes": OrdenProduccion.objects.filter(estado="Pendiente").count(),
        "proceso": OrdenProduccion.objects.filter(estado="Proceso").count(),
        "terminadas": OrdenProduccion.objects.filter(estado="Terminado").count(),
    }

    return JsonResponse(data)
