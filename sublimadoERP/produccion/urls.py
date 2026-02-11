from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_ordenes, name="lista_ordenes"),
    path('crear/', views.crear_orden, name="crear_orden"),
    path('editar/<int:id>/', views.editar_orden, name="editar_orden"),
    path('eliminar/<int:id>/', views.eliminar_orden, name="eliminar_orden"),

    # API TIEMPO REAL
    path('api/dashboard/', views.api_dashboard, name="api_dashboard"),
]
