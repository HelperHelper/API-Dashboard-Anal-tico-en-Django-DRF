from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# creación de modelos.



class Proyecto(models.Model):
    ESTADO_CHOICES = [
        ("activo", "Activo"),
        ("finalizado", "Finalizado"),
        ("pausado", "Pausado"),
    ]

    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default="activo")
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField(null=True, blank=True)
    avance = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["estado"]),
        ]

    def __str__(self):
        return self.nombre


class Actividad(models.Model):
    proyecto = models.ForeignKey(Proyecto, related_name="actividades", on_delete=models.CASCADE)
    nombre = models.CharField(max_length=200)
    completada = models.BooleanField(default=False)


class Indicador(models.Model):
    proyecto = models.ForeignKey(Proyecto, related_name="indicadores", on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    valor = models.FloatField()
    umbral_minimo = models.FloatField()

    def es_critico(self):
        return self.valor < self.umbral_minimo


class Reporte(models.Model):
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE)
    fecha = models.DateField(auto_now_add=True)
    resumen = models.JSONField()