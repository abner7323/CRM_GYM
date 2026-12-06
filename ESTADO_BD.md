# Estado actual de MongoDB: `gimnasio`

Consulta de solo lectura con `pymongo`; estado observado el 26 de noviembre de 2026. Se excluyen claves de contrase?as, hashes, tokens y datos de sesi?n (`session_data`). Los valores BSON no nativos de JSON se representan como texto. Un validador `{}` indica que no hay validador configurado.

## Colecciones y conteos

- `auth_group`: 0
- `auth_group_permissions`: 0
- `auth_permission`: 64
- `auth_user`: 5
- `auth_user_groups`: 0
- `auth_user_user_permissions`: 0
- `categorias`: 5
- `clases`: 6
- `contactos`: 0
- `django_admin_log`: 0
- `django_content_type`: 16
- `django_migrations`: 6
- `django_session`: 11
- `entrenadores`: 4
- `pedidos`: 2
- `planes`: 3
- `productos`: 12
- `promociones`: 0

## Esquemas, ?ndices y ejemplos

### `auth_group`

**Documentos:** 0. **Uso en Django:** autenticaci?n Django: grupos.

**Validador actual:**

```json
{}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  },
  {
    "v": 2,
    "key": {
      "name": 1
    },
    "name": "auth_group_name_a6ea08ec_uniq",
    "unique": true,
    "partialFilterExpression": {
      "name": {
        "$gte": ""
      }
    }
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[]
```

### `auth_group_permissions`

**Documentos:** 0. **Uso en Django:** relaci?n Django grupos-permisos.

**Validador actual:**

```json
{}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  },
  {
    "v": 2,
    "key": {
      "group_id": 1
    },
    "name": "auth_group_permissions_group_id_b120cbf9"
  },
  {
    "v": 2,
    "key": {
      "permission_id": 1
    },
    "name": "auth_group_permissions_permission_id_84c5c92e"
  },
  {
    "v": 2,
    "key": {
      "group_id": 1,
      "permission_id": 1
    },
    "name": "auth_group_permissions_group_id_permission_id_0cd325b0_uniq",
    "unique": true,
    "partialFilterExpression": {
      "group_id": {
        "$gte": -9223372036854775808,
        "$lte": 9223372036854775807
      },
      "permission_id": {
        "$gte": -9223372036854775808,
        "$lte": 9223372036854775807
      }
    }
  },
  {
    "v": 2,
    "key": {
      "group_id": 1,
      "permission_id": 1
    },
    "name": "auth_group_permissions_group_id_permission_id_0cd325b0_uniq_objectid_v2",
    "unique": true,
    "partialFilterExpression": {
      "group_id": {
        "$gte": "000000000000000000000000",
        "$lte": "ffffffffffffffffffffffff"
      },
      "permission_id": {
        "$gte": "000000000000000000000000",
        "$lte": "ffffffffffffffffffffffff"
      }
    }
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[]
```

### `auth_permission`

**Documentos:** 64. **Uso en Django:** autenticaci?n Django: permisos.

**Validador actual:**

```json
{}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  },
  {
    "v": 2,
    "key": {
      "content_type_id": 1
    },
    "name": "auth_permission_content_type_id_2f476e4b"
  },
  {
    "v": 2,
    "key": {
      "content_type_id": 1,
      "codename": 1
    },
    "name": "auth_permission_content_type_id_codename_01ab375a_uniq",
    "unique": true,
    "partialFilterExpression": {
      "content_type_id": {
        "$gte": "000000000000000000000000",
        "$lte": "ffffffffffffffffffffffff"
      },
      "codename": {
        "$gte": ""
      }
    }
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[
  {
    "_id": "6b04f3b9eaa8b0c9947c4986",
    "name": "Can add log entry",
    "codename": "add_logentry",
    "content_type_id": "6b04f3b9eaa8b0c9947c4985"
  },
  {
    "_id": "6b04f3b9eaa8b0c9947c4987",
    "name": "Can change log entry",
    "codename": "change_logentry",
    "content_type_id": "6b04f3b9eaa8b0c9947c4985"
  }
]
```

### `auth_user`

**Documentos:** 5. **Uso en Django:** usuarios y autenticaci?n Django.

**Validador actual:**

```json
{}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  },
  {
    "v": 2,
    "key": {
      "username": 1
    },
    "name": "auth_user_username_6821ab7c_uniq",
    "unique": true,
    "partialFilterExpression": {
      "username": {
        "$gte": ""
      }
    }
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[
  {
    "_id": "6b04f3cff95e2ae7605d7702",
    "last_login": "2026-11-24T19:34:22.694000",
    "is_superuser": true,
    "username": "admin_prueba_fn",
    "first_name": "",
    "last_name": "",
    "email": "admin@fuerzanorte.mx",
    "is_staff": true,
    "is_active": true,
    "date_joined": "2026-11-24T02:17:51.139000"
  },
  {
    "_id": "6b05d49f7168b9721181b38d",
    "last_login": "2026-11-24T19:05:29.643000",
    "is_superuser": false,
    "username": "alex7323",
    "first_name": "",
    "last_name": "",
    "email": "",
    "is_staff": false,
    "is_active": true,
    "date_joined": "2026-11-24T18:17:02.266000"
  }
]
```

### `auth_user_groups`

**Documentos:** 0. **Uso en Django:** relaci?n Django usuario-grupos.

**Validador actual:**

```json
{}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  },
  {
    "v": 2,
    "key": {
      "user_id": 1
    },
    "name": "auth_user_groups_user_id_6a12ed8b"
  },
  {
    "v": 2,
    "key": {
      "group_id": 1
    },
    "name": "auth_user_groups_group_id_97559544"
  },
  {
    "v": 2,
    "key": {
      "user_id": 1,
      "group_id": 1
    },
    "name": "auth_user_groups_user_id_group_id_94350c0c_uniq",
    "unique": true,
    "partialFilterExpression": {
      "user_id": {
        "$gte": -9223372036854775808,
        "$lte": 9223372036854775807
      },
      "group_id": {
        "$gte": -9223372036854775808,
        "$lte": 9223372036854775807
      }
    }
  },
  {
    "v": 2,
    "key": {
      "user_id": 1,
      "group_id": 1
    },
    "name": "auth_user_groups_user_id_group_id_94350c0c_uniq_objectid_v2",
    "unique": true,
    "partialFilterExpression": {
      "user_id": {
        "$gte": "000000000000000000000000",
        "$lte": "ffffffffffffffffffffffff"
      },
      "group_id": {
        "$gte": "000000000000000000000000",
        "$lte": "ffffffffffffffffffffffff"
      }
    }
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[]
```

### `auth_user_user_permissions`

**Documentos:** 0. **Uso en Django:** relaci?n Django usuario-permisos.

**Validador actual:**

```json
{}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  },
  {
    "v": 2,
    "key": {
      "user_id": 1
    },
    "name": "auth_user_user_permissions_user_id_a95ead1b"
  },
  {
    "v": 2,
    "key": {
      "permission_id": 1
    },
    "name": "auth_user_user_permissions_permission_id_1fbb5f2c"
  },
  {
    "v": 2,
    "key": {
      "user_id": 1,
      "permission_id": 1
    },
    "name": "auth_user_user_permissions_user_id_permission_id_14a6b632_uniq",
    "unique": true,
    "partialFilterExpression": {
      "user_id": {
        "$gte": -9223372036854775808,
        "$lte": 9223372036854775807
      },
      "permission_id": {
        "$gte": -9223372036854775808,
        "$lte": 9223372036854775807
      }
    }
  },
  {
    "v": 2,
    "key": {
      "user_id": 1,
      "permission_id": 1
    },
    "name": "auth_user_user_permissions_user_id_permission_id_14a6b632_uniq_objectid_v2",
    "unique": true,
    "partialFilterExpression": {
      "user_id": {
        "$gte": "000000000000000000000000",
        "$lte": "ffffffffffffffffffffffff"
      },
      "permission_id": {
        "$gte": "000000000000000000000000",
        "$lte": "ffffffffffffffffffffffff"
      }
    }
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[]
```

### `categorias`

**Documentos:** 5. **Uso en Django:** core y tienda: categor?as/panel.

**Validador actual:**

```json
{
  "$jsonSchema": {
    "bsonType": "object",
    "required": [
      "nombre",
      "slug"
    ],
    "properties": {
      "nombre": {
        "bsonType": "string"
      },
      "slug": {
        "bsonType": "string"
      },
      "imagen": {
        "bsonType": "string"
      },
      "activo": {
        "bsonType": "bool"
      }
    }
  }
}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  },
  {
    "v": 2,
    "key": {
      "slug": 1
    },
    "name": "slug_1",
    "unique": true
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[
  {
    "_id": "6b04eb0fa342ea410f3a73fb",
    "nombre": "Proteínas",
    "slug": "proteinas"
  },
  {
    "_id": "6b04eb0fa342ea410f3a73fc",
    "nombre": "Creatina",
    "slug": "creatina"
  }
]
```

### `clases`

**Documentos:** 6. **Uso en Django:** core: clases y horarios.

**Validador actual:**

```json
{
  "$jsonSchema": {
    "bsonType": "object",
    "required": [
      "nombre",
      "dia",
      "hora_inicio",
      "duracion_min",
      "entrenador_id",
      "cupo"
    ],
    "properties": {
      "nombre": {
        "bsonType": "string"
      },
      "dia": {
        "enum": [
          "Lunes",
          "Martes",
          "Miércoles",
          "Jueves",
          "Viernes",
          "Sábado",
          "Domingo"
        ]
      },
      "hora_inicio": {
        "bsonType": "string"
      },
      "duracion_min": {
        "bsonType": "int",
        "minimum": 15
      },
      "entrenador_id": {
        "bsonType": "objectId"
      },
      "cupo": {
        "bsonType": "int",
        "minimum": 1
      }
    }
  }
}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  },
  {
    "v": 2,
    "key": {
      "dia": 1,
      "hora_inicio": 1
    },
    "name": "dia_1_hora_inicio_1"
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[
  {
    "_id": "6b04eb0fa342ea410f3a73f5",
    "nombre": "Fuerza total",
    "dia": "Lunes",
    "hora_inicio": "07:00",
    "duracion_min": 60,
    "entrenador_id": "6b04eb0fa342ea410f3a73f1",
    "cupo": 20
  },
  {
    "_id": "6b04eb0fa342ea410f3a73f6",
    "nombre": "Yoga matutino",
    "dia": "Martes",
    "hora_inicio": "08:00",
    "duracion_min": 60,
    "entrenador_id": "6b04eb0fa342ea410f3a73f2",
    "cupo": 15
  }
]
```

### `contactos`

**Documentos:** 0. **Uso en Django:** core: contacto y panel.

**Validador actual:**

```json
{
  "$jsonSchema": {
    "bsonType": "object",
    "required": [
      "nombre",
      "email",
      "mensaje",
      "fecha"
    ],
    "properties": {
      "nombre": {
        "bsonType": "string"
      },
      "email": {
        "bsonType": "string"
      },
      "mensaje": {
        "bsonType": "string"
      },
      "fecha": {
        "bsonType": "date"
      },
      "leido": {
        "bsonType": "bool"
      }
    }
  }
}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[]
```

### `django_admin_log`

**Documentos:** 0. **Uso en Django:** admin y panel Django.

**Validador actual:**

```json
{}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  },
  {
    "v": 2,
    "key": {
      "content_type_id": 1
    },
    "name": "django_admin_log_content_type_id_c4bce8eb"
  },
  {
    "v": 2,
    "key": {
      "user_id": 1
    },
    "name": "django_admin_log_user_id_c564eba6"
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[]
```

### `django_content_type`

**Documentos:** 16. **Uso en Django:** framework Django: tipos de contenido.

**Validador actual:**

```json
{}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  },
  {
    "v": 2,
    "key": {
      "app_label": 1,
      "model": 1
    },
    "name": "django_content_type_app_label_model_76bd3d3b_uniq",
    "unique": true,
    "partialFilterExpression": {
      "app_label": {
        "$gte": ""
      },
      "model": {
        "$gte": ""
      }
    }
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[
  {
    "_id": "6b04f3b9eaa8b0c9947c4985",
    "app_label": "admin",
    "model": "logentry"
  },
  {
    "_id": "6b04f3b9eaa8b0c9947c498a",
    "app_label": "auth",
    "model": "group"
  }
]
```

### `django_migrations`

**Documentos:** 6. **Uso en Django:** framework Django: migraciones.

**Validador actual:**

```json
{}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[
  {
    "_id": "6b04ef6681cc18baf6a60c73",
    "app": "contenttypes",
    "name": "0001_initial",
    "applied": "2026-11-24T01:59:02.480000"
  },
  {
    "_id": "6b04f3b9eaa8b0c9947c4982",
    "app": "auth",
    "name": "0001_initial",
    "applied": "2026-11-24T02:17:29.764000"
  }
]
```

### `django_session`

**Documentos:** 11. **Uso en Django:** sesiones Django, incluida la sesi?n de carrito.

**Validador actual:**

```json
{}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  },
  {
    "v": 2,
    "key": {
      "session_key": 1
    },
    "name": "django_session_session_key_c0390e0f_uniq",
    "unique": true,
    "partialFilterExpression": {
      "session_key": {
        "$gte": ""
      }
    }
  },
  {
    "v": 2,
    "key": {
      "expire_date": 1
    },
    "name": "django_session_expire_date_a5c62663"
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[
  {
    "_id": "6b05d7778b272c8c8ea72296",
    "session_key": "79d4a4diqex3hdcl904btsbnifgc7gy6",
    "expire_date": "2026-12-08T18:29:11.350000"
  },
  {
    "_id": "6b05d7825128c6f6140418c9",
    "session_key": "rxz5ew1zejh6gzyhv4c1q1gqgi0zta9r",
    "expire_date": "2026-12-08T18:29:22.556000"
  }
]
```

### `entrenadores`

**Documentos:** 4. **Uso en Django:** core: entrenadores.

**Validador actual:**

```json
{
  "$jsonSchema": {
    "bsonType": "object",
    "required": [
      "nombre",
      "especialidad"
    ],
    "properties": {
      "nombre": {
        "bsonType": "string"
      },
      "especialidad": {
        "bsonType": "string"
      },
      "foto": {
        "bsonType": "string"
      },
      "bio": {
        "bsonType": "string"
      }
    }
  }
}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[
  {
    "_id": "6b04eb0fa342ea410f3a73f1",
    "nombre": "Carlos Méndez",
    "especialidad": "Fuerza y musculación",
    "foto": "entrenadores/carlos.jpg"
  },
  {
    "_id": "6b04eb0fa342ea410f3a73f2",
    "nombre": "Laura Ramírez",
    "especialidad": "Yoga y movilidad",
    "foto": "entrenadores/laura.jpg"
  }
]
```

### `pedidos`

**Documentos:** 2. **Uso en Django:** pedidos: checkout, historial y panel.

**Validador actual:**

```json
{
  "$jsonSchema": {
    "bsonType": "object",
    "required": [
      "cliente",
      "items",
      "total",
      "estado",
      "fecha"
    ],
    "properties": {
      "usuario_id": {
        "bsonType": [
          "objectId",
          "int",
          "string",
          "null"
        ]
      },
      "cliente": {
        "bsonType": "object",
        "required": [
          "nombre",
          "email",
          "direccion"
        ],
        "properties": {
          "nombre": {
            "bsonType": "string"
          },
          "email": {
            "bsonType": "string"
          },
          "telefono": {
            "bsonType": "string"
          },
          "direccion": {
            "bsonType": "string"
          }
        }
      },
      "items": {
        "bsonType": "array",
        "minItems": 1,
        "items": {
          "bsonType": "object",
          "required": [
            "producto_id",
            "nombre",
            "precio",
            "cantidad"
          ],
          "properties": {
            "producto_id": {
              "bsonType": "objectId"
            },
            "nombre": {
              "bsonType": "string"
            },
            "precio": {
              "bsonType": "number"
            },
            "cantidad": {
              "bsonType": "int",
              "minimum": 1
            }
          }
        }
      },
      "total": {
        "bsonType": "number",
        "minimum": 0
      },
      "estado": {
        "enum": [
          "pendiente",
          "pagado",
          "enviado",
          "entregado",
          "cancelado"
        ]
      },
      "fecha": {
        "bsonType": "date"
      }
    }
  }
}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  },
  {
    "v": 2,
    "key": {
      "usuario_id": 1,
      "fecha": -1
    },
    "name": "usuario_id_1_fecha_-1"
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[
  {
    "_id": "6b05d7c7200d6ce6c76a4efe",
    "usuario_id": "6b05d7c7200d6ce6c76a4efb",
    "cliente": {
      "nombre": "Usuario Checkout",
      "email": "checkout-ok@example.test",
      "telefono": "",
      "direccion": "Direccion de prueba"
    },
    "items": [
      {
        "producto_id": "6b04eb0fa342ea410f3a7400",
        "nombre": "Whey Protein 2 lb",
        "precio": "649",
        "cantidad": 1
      }
    ],
    "total": "649",
    "estado": "pendiente",
    "fecha": "2026-11-24T18:30:31.253000"
  },
  {
    "_id": "6b05e69e18604904b842f23f",
    "usuario_id": "6b05d49f7168b9721181b38d",
    "cliente": {
      "nombre": "Abner",
      "email": "abner7323@gmail.com",
      "telefono": "9935756388",
      "direccion": "cvhabsidvubsuvda"
    },
    "items": [
      {
        "producto_id": "6b04eb0fa342ea410f3a7402",
        "nombre": "Proteína vegana 2 lb",
        "precio": "699",
        "cantidad": 1
      },
      {
        "producto_id": "6b04eb0fa342ea410f3a7401",
        "nombre": "Whey Protein 5 lb",
        "precio": "1399",
        "cantidad": 1
      },
      {
        "producto_id": "6b04eb0fa342ea410f3a7404",
        "nombre": "Creatina monohidratada 1 kg",
        "precio": "1099",
        "cantidad": 1
      },
      {
        "producto_id": "6b04eb0fa342ea410f3a7405",
        "nombre": "Pre-entreno Fuego",
        "precio": "549",
        "cantidad": 1
      }
    ],
    "total": "3746",
    "estado": "pendiente",
    "fecha": "2026-11-24T19:33:50.447000"
  }
]
```

### `planes`

**Documentos:** 3. **Uso en Django:** core: planes y panel.

**Validador actual:**

```json
{
  "$jsonSchema": {
    "bsonType": "object",
    "required": [
      "nombre",
      "precio",
      "duracion_dias",
      "activo"
    ],
    "properties": {
      "nombre": {
        "bsonType": "string"
      },
      "precio": {
        "bsonType": "number",
        "minimum": 0
      },
      "duracion_dias": {
        "bsonType": "int",
        "minimum": 1
      },
      "beneficios": {
        "bsonType": "array",
        "items": {
          "bsonType": "string"
        }
      },
      "activo": {
        "bsonType": "bool"
      }
    }
  }
}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  },
  {
    "v": 2,
    "key": {
      "nombre": 1
    },
    "name": "nombre_1",
    "unique": true
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[
  {
    "_id": "6b04eb0fa342ea410f3a73ee",
    "nombre": "Básico",
    "precio": 399,
    "duracion_dias": 30,
    "activo": true,
    "beneficios": [
      "Acceso a sala de pesas",
      "Regaderas y lockers"
    ]
  },
  {
    "_id": "6b04eb0fa342ea410f3a73ef",
    "nombre": "Premium",
    "precio": 699,
    "duracion_dias": 30,
    "activo": true,
    "beneficios": [
      "Todo lo del Básico",
      "Clases grupales ilimitadas",
      "Valoración física"
    ]
  }
]
```

### `productos`

**Documentos:** 12. **Uso en Django:** core, tienda, carrito, pedidos y panel.

**Validador actual:**

```json
{
  "$jsonSchema": {
    "bsonType": "object",
    "required": [
      "nombre",
      "slug",
      "precio",
      "stock",
      "categoria_id",
      "activo"
    ],
    "properties": {
      "nombre": {
        "bsonType": "string"
      },
      "slug": {
        "bsonType": "string"
      },
      "descripcion": {
        "bsonType": "string"
      },
      "precio": {
        "bsonType": "number",
        "minimum": 0
      },
      "stock": {
        "bsonType": "int",
        "minimum": 0
      },
      "imagen": {
        "bsonType": "string"
      },
      "categoria_id": {
        "bsonType": "objectId"
      },
      "destacado": {
        "bsonType": "bool"
      },
      "activo": {
        "bsonType": "bool"
      },
      "galeria": {
        "bsonType": "array",
        "items": {
          "bsonType": "string"
        }
      }
    }
  }
}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  },
  {
    "v": 2,
    "key": {
      "slug": 1
    },
    "name": "slug_1",
    "unique": true
  },
  {
    "v": 2,
    "key": {
      "categoria_id": 1,
      "precio": 1
    },
    "name": "categoria_id_1_precio_1"
  },
  {
    "v": 2,
    "key": {
      "_fts": "text",
      "_ftsx": 1
    },
    "name": "nombre_text_descripcion_text",
    "weights": {
      "descripcion": 1,
      "nombre": 1
    },
    "default_language": "english",
    "language_override": "language",
    "textIndexVersion": 3
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[
  {
    "_id": "6b04eb0fa342ea410f3a7400",
    "nombre": "Whey Protein 2 lb",
    "slug": "whey-protein-2lb",
    "descripcion": "Proteína de suero sabor chocolate.",
    "precio": 649,
    "stock": 39,
    "imagen": "productos/whey2.jpg",
    "categoria_id": "6b04eb0fa342ea410f3a73fb",
    "destacado": true,
    "activo": true
  },
  {
    "_id": "6b04eb0fa342ea410f3a7401",
    "nombre": "Whey Protein 5 lb",
    "slug": "whey-protein-5lb",
    "descripcion": "Proteína de suero, rendimiento por 70 porciones.",
    "precio": 1399,
    "stock": 24,
    "imagen": "productos/whey5.jpg",
    "categoria_id": "6b04eb0fa342ea410f3a73fb",
    "destacado": true,
    "activo": true
  }
]
```

### `promociones`

**Documentos:** 0. **Uso en Django:** tienda: precios y panel.

**Validador actual:**

```json
{
  "$jsonSchema": {
    "bsonType": "object",
    "required": [
      "nombre",
      "fecha_inicio",
      "fecha_fin",
      "activa",
      "pausada"
    ],
    "oneOf": [
      {
        "required": [
          "producto_id"
        ],
        "properties": {
          "producto_id": {
            "bsonType": "objectId"
          },
          "categoria_id": {
            "bsonType": "null"
          }
        }
      },
      {
        "required": [
          "categoria_id"
        ],
        "properties": {
          "categoria_id": {
            "bsonType": "objectId"
          },
          "producto_id": {
            "bsonType": "null"
          }
        }
      }
    ],
    "anyOf": [
      {
        "required": [
          "descuento_porcentaje"
        ]
      },
      {
        "required": [
          "precio_oferta"
        ]
      }
    ],
    "properties": {
      "nombre": {
        "bsonType": "string"
      },
      "producto_id": {
        "bsonType": [
          "objectId",
          "null"
        ]
      },
      "categoria_id": {
        "bsonType": [
          "objectId",
          "null"
        ]
      },
      "descuento_porcentaje": {
        "bsonType": [
          "number",
          "null"
        ],
        "minimum": 0.01,
        "maximum": 100
      },
      "precio_oferta": {
        "bsonType": [
          "number",
          "null"
        ],
        "minimum": 0
      },
      "fecha_inicio": {
        "bsonType": "date"
      },
      "fecha_fin": {
        "bsonType": "date"
      },
      "activa": {
        "bsonType": "bool"
      },
      "pausada": {
        "bsonType": "bool"
      }
    },
    "allOf": [
      {
        "oneOf": [
          {
            "required": [
              "descuento_porcentaje"
            ],
            "properties": {
              "descuento_porcentaje": {
                "bsonType": "number"
              },
              "precio_oferta": {
                "bsonType": "null"
              }
            }
          },
          {
            "required": [
              "precio_oferta"
            ],
            "properties": {
              "precio_oferta": {
                "bsonType": "number"
              },
              "descuento_porcentaje": {
                "bsonType": "null"
              }
            }
          }
        ]
      }
    ]
  }
}
```

**?ndices:**

```json
[
  {
    "v": 2,
    "key": {
      "_id": 1
    },
    "name": "_id_"
  }
]
```

**Ejemplos (m?ximo dos):**

```json
[]
```

## Archivos principales del proyecto

- `manage.py`: comandos Django.
- `config/settings.py`: configuraci?n y conexi?n MongoDB.
- `config/urls.py`: rutas ra?z y montaje de apps.
- `config/panel_admin.py`, `config/panel_dashboard.py`: panel e indicadores.
- `core/models.py`: modelos vinculados a colecciones de negocio.
- `core/views.py`, `core/urls.py`: p?ginas del gimnasio y contacto.
- `tienda/`: cat?logo, carrito, precios promocionales y admin.
- `pedidos/`: checkout e historial.
- `usuarios/`: registro, login, logout y perfil.
- `templates/`: plantillas Django.
- `static/`: CSS, JavaScript e im?genes.
- `media/`: archivos cargados desde el panel.
- `mongo_migrations/`: migraciones Django para componentes internos.
- `scripts/verificar_conexion.py`: comprobaci?n de conexi?n.
- `scripts/crear_bd_gimnasio.js`: inicializaci?n; no se ejecut?.
- `README.md`: instrucciones de uso local.
- `requirements.txt`: dependencias Python.
- `PROGRESO.md`: etapas y bit?cora.
