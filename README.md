# M7_AE2_ABP — Django + MySQL (CRUD con ORM)

Proyecto individual para configurar Django con MySQL y realizar operaciones CRUD usando el ORM.

## Tecnologías
- Python 
- Django 
- MySQL 
- mysqlclient

## Requisitos previos
- Tener MySQL instalado y accesible.
- Contar con Python y `pip`.
- (Opcional) Visual Studio Build Tools en Windows.

## 1) Instalación
```bash
python -m venv .venv
# Linux/macOS/WSL
source .venv/bin/activate
# Windows PowerShell
#.venv\Scripts\Activate.ps1 

pip install --upgrade pip
pip install "Django
pip install mysqlclient
pip freeze > requirements.txt
```

## Configurar base de datos MySQL

En MySQL:
```sql
CREATE DATABASE mi_proyecto_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'mi_user'@'%' IDENTIFIED BY 'mi_password_seguro';
GRANT ALL PRIVILEGES ON mi_proyecto_db.* TO 'mi_user'@'%';
FLUSH PRIVILEGES;

```

## Crear proyecto y app

```bash
django-admin startproject mi_proyecto
cd mi_proyecto
python manage.py startapp productos

```

En ``mi_proyecto/mi_proyecto/setting.py`` ajustar ``DATABASES``:

```python
DATABASES = {
  'default': {
    'ENGINE': 'django.db.backends.mysql',
    'NAME': 'mi_proyecto_db',
    'USER': 'mi_user',
    'PASSWORD': 'mi_password_seguro',
    'HOST': 'localhost',
    'PORT': '3306',
    'OPTIONS': {'charset': 'utf8mb4'}
  }
}

```

agregar ``productos`` a ``INSTALLED_APPS``

## Model ``Producto``

Archivo ``productos/models.py:

```python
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
        indexes = [models.Index(fields=["nombre"])]

    def __str__(self):
        return f"{self.nombre} (${self.precio})"

```


## Migraciones 

```bash
python manage.py makemigrations
python manage.py migrate
```

## CRUD en Django shell

```bash
python manage.py shell

```

```python
from productos.models import Producto

# Crear
p = Producto(nombre="Carpa Premium 20m", descripcion="Carpa de alta resistencia para 500 personas.", precio=899999.90, stock=3)
p.save()

# Leer
prod = Producto.objects.get(nombre="Carpa Premium 20m")
print(prod.id, prod.nombre, prod.precio, prod.stock, prod.fecha_creacion)

# Actualizar
prod.precio = 879999.90
prod.save(update_fields=["precio"])

# Eliminar
prod.delete()

```

1[!img](./evidencia/image.png)



⌨️ con ❤️ por [Abraham Lillo](https://github.com/toffycaluga)