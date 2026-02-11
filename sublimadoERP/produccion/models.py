from django.db import models

class OrdenProduccion(models.Model):

    ESTADOS = [
        ('colorimetria', 'Colorimetría'),
        ('diseno', 'Diseño'),
        ('planeacion', 'Planeación'),
        ('logistica', 'Logística'),
        ('plotter', 'Plotter'),
        ('preparacion', 'Preparación'),
        ('sublimado', 'Sublimado'),
        ('finalizado', 'Finalizado'),
    ]

    nombre = models.CharField(max_length=100)
    cliente = models.CharField(max_length=100)
    fecha = models.DateField(auto_now_add=True)

    estado = models.CharField(
        max_length=50,
        choices=ESTADOS,
        default='colorimetria'
    )

    observaciones = models.TextField(blank=True)

    def __str__(self):
        return self.nombre
