from django.shortcuts import render
from .models import OrdenProduccion

def lista_ordenes(request):
    ordenes = OrdenProduccion.objects.all()
    return render(request, "produccion/lista_ordenes.html", {"ordenes": ordenes})
