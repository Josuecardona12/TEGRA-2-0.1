from django.urls import path
from .views import dashboard, lista_ordenes, crear_orden, editar_orden, eliminar_orden

urlpatterns = [

    path('', dashboard, name='dashboard'),

    path('ordenes/', lista_ordenes, name='lista_ordenes'),

    path('ordenes/crear/', crear_orden, name='crear_orden'),

    path('ordenes/editar/<int:id>/', editar_orden, name='editar_orden'),

    path('ordenes/eliminar/<int:id>/', eliminar_orden, name='eliminar_orden'),

]
