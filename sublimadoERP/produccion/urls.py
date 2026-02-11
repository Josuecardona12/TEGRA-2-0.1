from django.urls import path
from . import views

urlpatterns = [
    path("", views.lista_ordenes, name="lista_ordenes"),
]
