from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=150, unique=True)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "productos"
        ordering = ["-fecha_creacion"]
        indexes = [
            models.Index(fields=["nombre"]),
        ]

    def __str__(self):
        return f"{self.nombre} (${self.precio})"
