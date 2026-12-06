from decimal import Decimal
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.db import models
from django_mongodb_backend.fields import ArrayField, ObjectIdField, EmbeddedModelField, EmbeddedModelArrayField
from django_mongodb_backend.models import EmbeddedModel

DIAS_SEMANA = ("Lunes", "Martes", "Mi\u00e9rcoles", "Jueves", "Viernes", "S\u00e1bado", "Domingo")
ESTADOS_PEDIDO = ("pendiente", "pagado", "enviado", "entregado", "cancelado")
VALIDAR_HORA = RegexValidator(
    regex=r"^(?:[01]\d|2[0-3]):[0-5]\d$",
    message="Usa el formato de 24 horas HH:MM.",
)

class ColeccionExistente(models.Model):
    """Base de solo lectura para colecciones gestionadas fuera de Django."""
    class Meta:
        abstract = True
        managed = False

class Plan(ColeccionExistente):
    nombre = models.CharField(max_length=120)
    precio = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal("0"))])
    duracion_dias = models.SmallIntegerField(validators=[MinValueValidator(1)])
    beneficios = ArrayField(models.CharField(max_length=250), blank=True, default=list)
    activo = models.BooleanField(default=True)
    class Meta(ColeccionExistente.Meta): db_table = "planes"; verbose_name = "plan"; verbose_name_plural = "Planes"
    def __str__(self): return self.nombre

class Entrenador(ColeccionExistente):
    nombre = models.CharField(max_length=120)
    especialidad = models.CharField(max_length=160)
    foto = models.CharField(max_length=255, blank=True)
    bio = models.TextField(blank=True)
    class Meta(ColeccionExistente.Meta): db_table = "entrenadores"; verbose_name = "entrenador"; verbose_name_plural = "Entrenadores"
    def __str__(self): return self.nombre

class Clase(ColeccionExistente):
    nombre = models.CharField(max_length=120)
    dia = models.CharField(max_length=20, choices=[(dia, dia) for dia in DIAS_SEMANA])
    hora_inicio = models.CharField(max_length=5, validators=[VALIDAR_HORA])
    duracion_min = models.SmallIntegerField(validators=[MinValueValidator(15)])
    entrenador = ObjectIdField(db_column="entrenador_id")
    cupo = models.SmallIntegerField(validators=[MinValueValidator(1)])
    class Meta(ColeccionExistente.Meta): db_table = "clases"; verbose_name = "clase"; verbose_name_plural = "Clases y horarios"
    def __str__(self): return f"{self.nombre} · {self.dia} {self.hora_inicio}"

class Categoria(ColeccionExistente):
    nombre = models.CharField(max_length=100)
    slug = models.SlugField(max_length=120)
    imagen = models.CharField(max_length=255, blank=True)
    activo = models.BooleanField(default=True)
    class Meta(ColeccionExistente.Meta): db_table = "categorias"; verbose_name = "categoría"; verbose_name_plural = "Categorías"
    def __str__(self): return self.nombre

class Producto(ColeccionExistente):
    nombre = models.CharField(max_length=180)
    slug = models.SlugField(max_length=180)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal("0"))])
    stock = models.SmallIntegerField(default=0, validators=[MinValueValidator(0)])
    imagen = models.CharField(max_length=255, blank=True)
    galeria = ArrayField(models.CharField(max_length=255), blank=True, default=list)
    categoria = ObjectIdField(db_column="categoria_id")
    destacado = models.BooleanField(default=False)
    activo = models.BooleanField(default=True)
    class Meta(ColeccionExistente.Meta): db_table = "productos"; verbose_name = "producto"; verbose_name_plural = "Productos"
    def __str__(self): return self.nombre

class ClienteEmbebido(EmbeddedModel):
    nombre = models.CharField(max_length=120)
    email = models.EmailField()
    telefono = models.CharField(max_length=40, blank=True)
    direccion = models.CharField(max_length=350)

class ItemPedidoEmbebido(EmbeddedModel):
    producto_id = ObjectIdField()
    nombre = models.CharField(max_length=180)
    precio = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal("0"))])
    # El esquema Mongo existente exige BSON int (32 bits), no long.
    cantidad = models.SmallIntegerField(validators=[MinValueValidator(1)])

class Pedido(ColeccionExistente):
    usuario_id = ObjectIdField(null=True, blank=True)
    cliente = EmbeddedModelField(ClienteEmbebido)
    items = EmbeddedModelArrayField(ItemPedidoEmbebido)
    total = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(Decimal("0"))])
    estado = models.CharField(max_length=20, choices=[(estado, estado.title()) for estado in ESTADOS_PEDIDO], default="pendiente")
    fecha = models.DateTimeField()
    class Meta(ColeccionExistente.Meta): db_table = "pedidos"; verbose_name = "pedido"; verbose_name_plural = "Pedidos"
    def __str__(self): return f"Pedido {self.pk} · {self.estado}"

class Promocion(ColeccionExistente):
    nombre = models.CharField(max_length=140)
    producto_id = ObjectIdField(null=True, blank=True)
    categoria_id = ObjectIdField(null=True, blank=True)
    descuento_porcentaje = models.DecimalField(
        max_digits=5, decimal_places=2, null=True, blank=True,
        validators=[MinValueValidator(Decimal("0.01")), MaxValueValidator(Decimal("100"))],
    )
    precio_oferta = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True,
        validators=[MinValueValidator(Decimal("0"))],
    )
    fecha_inicio = models.DateTimeField()
    fecha_fin = models.DateTimeField()
    activa = models.BooleanField(default=True)
    pausada = models.BooleanField(default=False)

    class Meta(ColeccionExistente.Meta):
        db_table = "promociones"
        verbose_name = "promoción"
        verbose_name_plural = "Promociones"

    def __str__(self): return self.nombre

class Contacto(ColeccionExistente):
    nombre = models.CharField(max_length=120)
    email = models.EmailField()
    mensaje = models.TextField()
    fecha = models.DateTimeField()
    leido = models.BooleanField(default=False)
    class Meta(ColeccionExistente.Meta): db_table = "contactos"; verbose_name = "mensaje de contacto"; verbose_name_plural = "Mensajes de contacto"
    def __str__(self): return f"{self.nombre} · {self.email}"
