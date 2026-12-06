// crear_bd_gimnasio.js
// Crea la base de datos "gimnasio" con colecciones, validaciones, índices y datos de ejemplo.
// Se puede ejecutar varias veces: borra y recrea las colecciones.

const g = db.getSiblingDB("gimnasio");

// ---------- 1. Limpiar colecciones anteriores ----------
["planes", "entrenadores", "clases", "categorias", "productos", "pedidos", "contactos", "promociones"]
  .forEach(c => g.getCollection(c).drop());

// ---------- 2. Colecciones con validación de esquema ----------
g.createCollection("planes", {
  validator: { $jsonSchema: {
    bsonType: "object",
    required: ["nombre", "precio", "duracion_dias", "activo"],
    properties: {
      nombre: { bsonType: "string" },
      precio: { bsonType: "number", minimum: 0 },
      duracion_dias: { bsonType: "int", minimum: 1 },
      beneficios: { bsonType: "array", items: { bsonType: "string" } },
      activo: { bsonType: "bool" }
    }
  }}
});

g.createCollection("entrenadores", {
  validator: { $jsonSchema: {
    bsonType: "object",
    required: ["nombre", "especialidad"],
    properties: {
      nombre: { bsonType: "string" },
      especialidad: { bsonType: "string" },
      foto: { bsonType: "string" },
      bio: { bsonType: "string" }
    }
  }}
});

g.createCollection("clases", {
  validator: { $jsonSchema: {
    bsonType: "object",
    required: ["nombre", "dia", "hora_inicio", "duracion_min", "entrenador_id", "cupo"],
    properties: {
      nombre: { bsonType: "string" },
      dia: { enum: ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"] },
      hora_inicio: { bsonType: "string" },
      duracion_min: { bsonType: "int", minimum: 15 },
      entrenador_id: { bsonType: "objectId" },
      cupo: { bsonType: "int", minimum: 1 }
    }
  }}
});

g.createCollection("categorias", {
  validator: { $jsonSchema: {
    bsonType: "object",
    required: ["nombre", "slug"],
    properties: {
      nombre: { bsonType: "string" }, slug: { bsonType: "string" },
      imagen: { bsonType: "string" }, activo: { bsonType: "bool" }
    }
  }}
});

g.createCollection("productos", {
  validator: { $jsonSchema: {
    bsonType: "object",
    required: ["nombre", "slug", "precio", "stock", "categoria_id", "activo"],
    properties: {
      nombre: { bsonType: "string" },
      slug: { bsonType: "string" },
      descripcion: { bsonType: "string" },
      precio: { bsonType: "number", minimum: 0 },
      stock: { bsonType: "int", minimum: 0 },
      imagen: { bsonType: "string" },
      galeria: { bsonType: "array", items: { bsonType: "string" } },
      categoria_id: { bsonType: "objectId" },
      destacado: { bsonType: "bool" },
      activo: { bsonType: "bool" }
    }
  }}
});

g.createCollection("pedidos", {
  validator: { $jsonSchema: {
    bsonType: "object",
    required: ["cliente", "items", "total", "estado", "fecha"],
    properties: {
      usuario_id: { bsonType: ["objectId", "int", "string", "null"] },
      cliente: {
        bsonType: "object",
        required: ["nombre", "email", "direccion"],
        properties: {
          nombre: { bsonType: "string" },
          email: { bsonType: "string" },
          telefono: { bsonType: "string" },
          direccion: { bsonType: "string" }
        }
      },
      items: {
        bsonType: "array",
        minItems: 1,
        items: {
          bsonType: "object",
          required: ["producto_id", "nombre", "precio", "cantidad"],
          properties: {
            producto_id: { bsonType: "objectId" },
            nombre: { bsonType: "string" },
            precio: { bsonType: "number" },
            cantidad: { bsonType: "int", minimum: 1 }
          }
        }
      },
      total: { bsonType: "number", minimum: 0 },
      estado: { enum: ["pendiente", "pagado", "enviado", "entregado", "cancelado"] },
      fecha: { bsonType: "date" }
    }
  }}
});

g.createCollection("contactos", {
  validator: { $jsonSchema: {
    bsonType: "object",
    required: ["nombre", "email", "mensaje", "fecha"],
    properties: {
      nombre: { bsonType: "string" },
      email: { bsonType: "string" },
      mensaje: { bsonType: "string" },
      fecha: { bsonType: "date" },
      leido: { bsonType: "bool" }
    }
  }}
});

g.createCollection("promociones", {
  validator: { $jsonSchema: {
    bsonType: "object",
    required: ["nombre", "fecha_inicio", "fecha_fin", "activa", "pausada"],
    oneOf: [
      { required: ["producto_id"], properties: {
        producto_id: { bsonType: "objectId" }, categoria_id: { bsonType: "null" }
      }},
      { required: ["categoria_id"], properties: {
        categoria_id: { bsonType: "objectId" }, producto_id: { bsonType: "null" }
      }}
    ],
    allOf: [{ oneOf: [
      { required: ["descuento_porcentaje"], properties: {
        descuento_porcentaje: { bsonType: "number" }, precio_oferta: { bsonType: "null" }
      }},
      { required: ["precio_oferta"], properties: {
        precio_oferta: { bsonType: "number" }, descuento_porcentaje: { bsonType: "null" }
      }}
    ]}],
    properties: {
      nombre: { bsonType: "string" },
      producto_id: { bsonType: ["objectId", "null"] },
      categoria_id: { bsonType: ["objectId", "null"] },
      descuento_porcentaje: { bsonType: ["number", "null"], minimum: 0.01, maximum: 100 },
      precio_oferta: { bsonType: ["number", "null"], minimum: 0 },
      fecha_inicio: { bsonType: "date" },
      fecha_fin: { bsonType: "date" },
      activa: { bsonType: "bool" },
      pausada: { bsonType: "bool" }
    }
  }}
});

// ---------- 3. Índices ----------
g.planes.createIndex({ nombre: 1 }, { unique: true });
g.categorias.createIndex({ slug: 1 }, { unique: true });
g.productos.createIndex({ slug: 1 }, { unique: true });
g.productos.createIndex({ categoria_id: 1, precio: 1 });
g.productos.createIndex({ nombre: "text", descripcion: "text" });
g.clases.createIndex({ dia: 1, hora_inicio: 1 });
g.pedidos.createIndex({ usuario_id: 1, fecha: -1 });

// ---------- 4. Datos de ejemplo ----------
g.planes.insertMany([
  { nombre: "Básico", precio: 399, duracion_dias: NumberInt(30), activo: true,
    beneficios: ["Acceso a sala de pesas", "Regaderas y lockers"] },
  { nombre: "Premium", precio: 699, duracion_dias: NumberInt(30), activo: true,
    beneficios: ["Todo lo del Básico", "Clases grupales ilimitadas", "Valoración física"] },
  { nombre: "Anual VIP", precio: 6500, duracion_dias: NumberInt(365), activo: true,
    beneficios: ["Todo lo del Premium", "Entrenador personal 2 veces al mes", "10% en la tienda"] }
]);

const ent = g.entrenadores.insertMany([
  { nombre: "Carlos Méndez", especialidad: "Fuerza y musculación", foto: "entrenadores/carlos.jpg" },
  { nombre: "Laura Ramírez", especialidad: "Yoga y movilidad", foto: "entrenadores/laura.jpg" },
  { nombre: "Diego Torres", especialidad: "CrossFit y funcional", foto: "entrenadores/diego.jpg" },
  { nombre: "Sofía Herrera", especialidad: "Spinning y cardio", foto: "entrenadores/sofia.jpg" }
]).insertedIds;

g.clases.insertMany([
  { nombre: "Fuerza total", dia: "Lunes", hora_inicio: "07:00", duracion_min: NumberInt(60), entrenador_id: ent[0], cupo: NumberInt(20) },
  { nombre: "Yoga matutino", dia: "Martes", hora_inicio: "08:00", duracion_min: NumberInt(60), entrenador_id: ent[1], cupo: NumberInt(15) },
  { nombre: "CrossFit", dia: "Miércoles", hora_inicio: "19:00", duracion_min: NumberInt(60), entrenador_id: ent[2], cupo: NumberInt(18) },
  { nombre: "Spinning", dia: "Jueves", hora_inicio: "18:00", duracion_min: NumberInt(45), entrenador_id: ent[3], cupo: NumberInt(25) },
  { nombre: "Funcional", dia: "Viernes", hora_inicio: "20:00", duracion_min: NumberInt(50), entrenador_id: ent[2], cupo: NumberInt(20) },
  { nombre: "Movilidad y estiramiento", dia: "Sábado", hora_inicio: "10:00", duracion_min: NumberInt(45), entrenador_id: ent[1], cupo: NumberInt(15) }
]);

const cat = g.categorias.insertMany([
  { nombre: "Proteínas", slug: "proteinas" },
  { nombre: "Creatina", slug: "creatina" },
  { nombre: "Pre-entreno", slug: "pre-entreno" },
  { nombre: "Vitaminas", slug: "vitaminas" },
  { nombre: "Accesorios", slug: "accesorios" }
]).insertedIds;

g.productos.insertMany([
  { nombre: "Whey Protein 2 lb", slug: "whey-protein-2lb", descripcion: "Proteína de suero sabor chocolate.", precio: 649, stock: NumberInt(40), imagen: "productos/whey2.jpg", categoria_id: cat[0], destacado: true, activo: true },
  { nombre: "Whey Protein 5 lb", slug: "whey-protein-5lb", descripcion: "Proteína de suero, rendimiento por 70 porciones.", precio: 1399, stock: NumberInt(25), imagen: "productos/whey5.jpg", categoria_id: cat[0], destacado: true, activo: true },
  { nombre: "Proteína vegana 2 lb", slug: "proteina-vegana-2lb", descripcion: "Mezcla de chícharo y arroz.", precio: 699, stock: NumberInt(18), imagen: "productos/vegana.jpg", categoria_id: cat[0], destacado: false, activo: true },
  { nombre: "Creatina monohidratada 300 g", slug: "creatina-300g", descripcion: "Creatina pura sin sabor.", precio: 449, stock: NumberInt(50), imagen: "productos/creatina300.jpg", categoria_id: cat[1], destacado: true, activo: true },
  { nombre: "Creatina monohidratada 1 kg", slug: "creatina-1kg", descripcion: "Presentación ahorro.", precio: 1099, stock: NumberInt(15), imagen: "productos/creatina1k.jpg", categoria_id: cat[1], destacado: false, activo: true },
  { nombre: "Pre-entreno Fuego", slug: "pre-entreno-fuego", descripcion: "Energía y enfoque, sabor frutos rojos.", precio: 549, stock: NumberInt(30), imagen: "productos/preentreno1.jpg", categoria_id: cat[2], destacado: true, activo: true },
  { nombre: "Pre-entreno sin estimulantes", slug: "pre-entreno-sin-estimulantes", descripcion: "Bombeo muscular sin cafeína.", precio: 499, stock: NumberInt(12), imagen: "productos/preentreno2.jpg", categoria_id: cat[2], destacado: false, activo: true },
  { nombre: "Multivitamínico diario", slug: "multivitaminico-diario", descripcion: "60 cápsulas.", precio: 299, stock: NumberInt(60), imagen: "productos/multi.jpg", categoria_id: cat[3], destacado: false, activo: true },
  { nombre: "Omega 3", slug: "omega-3", descripcion: "90 cápsulas de aceite de pescado.", precio: 349, stock: NumberInt(35), imagen: "productos/omega3.jpg", categoria_id: cat[3], destacado: false, activo: true },
  { nombre: "Shaker 700 ml", slug: "shaker-700ml", descripcion: "Con mezclador de acero.", precio: 129, stock: NumberInt(100), imagen: "productos/shaker.jpg", categoria_id: cat[4], destacado: false, activo: true },
  { nombre: "Guantes de entrenamiento", slug: "guantes-entrenamiento", descripcion: "Con soporte de muñeca.", precio: 249, stock: NumberInt(45), imagen: "productos/guantes.jpg", categoria_id: cat[4], destacado: false, activo: true },
  { nombre: "Cinturón de levantamiento", slug: "cinturon-levantamiento", descripcion: "Cuero, talla ajustable.", precio: 599, stock: NumberInt(10), imagen: "productos/cinturon.jpg", categoria_id: cat[4], destacado: true, activo: true }
]);

// ---------- 5. Resumen ----------
print("Base de datos: gimnasio");
["planes", "entrenadores", "clases", "categorias", "productos", "pedidos", "contactos"]
  .forEach(c => print(c.padEnd(14) + g.getCollection(c).countDocuments()));
