# Práctica 29: Documentación Avanzada con FastAPI

**Ficha: 3147246 | Semana 8 | Duración: 90 minutos**

> ⚠️ **POLÍTICA ANTI-COPIA**: Este material utiliza metodología genérica con tipos A/B/C/D. Todo el contenido instructivo es genérico y no contiene referencias a dominios específicos asignados. Solo la tabla administrativa contiene asignaciones reales de dominios.

## 📋 Objetivos de Aprendizaje

Al finalizar esta práctica, serás capaz de:

- Implementar documentación avanzada con Pydantic
- Configurar esquemas personalizados de OpenAPI
- Generar documentación interactiva completa
- Aplicar mejores prácticas de documentación API

## 🎯 Contexto del Proyecto

Trabajarás con una API genérica de **Tipo A** que requiere documentación profesional avanzada. Los ejemplos son completamente genéricos y aplicables a cualquier dominio.

## 📚 Fundamentos Teóricos

### Documentación Automática en FastAPI

FastAPI genera automáticamente documentación usando:

- **OpenAPI 3.0**: Especificación estándar para APIs
- **JSON Schema**: Para validación de datos
- **Swagger UI**: Interfaz interactiva
- **ReDoc**: Documentación alternativa

### Componentes Clave

```python
# Configuración avanzada de metadatos
from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.openapi.utils import get_openapi

app = FastAPI(
    title="API Tipo A - Sistema Genérico",
    description="Documentación avanzada para API genérica",
    version="2.0.0",
    contact={
        "name": "Equipo Desarrollo Tipo A",
        "email": "dev-tipoa@empresa.com",
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    },
)
```

## 🛠️ Configuración del Entorno

### 1. Estructura del Proyecto

```bash
proyecto-tipo-a/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py
│   ├── routers/
│   │   ├── __init__.py
│   │   └── items.py
│   └── docs/
│       ├── __init__.py
│       └── descriptions.py
├── requirements.txt
└── README.md
```

### 2. Dependencias Requeridas

```bash
# Instalar dependencias
pip install fastapi[all] uvicorn pydantic[email]
```

## 📝 Desarrollo Paso a Paso

### Paso 1: Configuración de Esquemas Avanzados

**Archivo: `app/models/schemas.py`**

```python
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List
from datetime import datetime
from enum import Enum

class StatusEnum(str, Enum):
    """Estados disponibles para elementos tipo A"""
    ACTIVO = "activo"
    INACTIVO = "inactivo"
    PENDIENTE = "pendiente"

class ElementoTipoABase(BaseModel):
    """Esquema base para elementos tipo A"""
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "codigo": "ELEM-001",
                "nombre": "Elemento Ejemplo Tipo A",
                "descripcion": "Descripción detallada del elemento",
                "valor_numerico": 150.75,
                "activo": True,
                "categoria": "categoria-a"
            }
        }
    )

    codigo: str = Field(
        ...,
        description="Código único del elemento",
        min_length=3,
        max_length=20,
        pattern="^[A-Z]{2,5}-[0-9]{3,6}$",
        examples=["ELEM-001", "PROD-12345", "SRV-999"]
    )

    nombre: str = Field(
        ...,
        description="Nombre descriptivo del elemento",
        min_length=5,
        max_length=100,
        examples=["Elemento Tipo A", "Producto Genérico", "Servicio Ejemplo"]
    )

    descripcion: Optional[str] = Field(
        None,
        description="Descripción detallada opcional",
        max_length=500,
        examples=["Descripción completa del elemento tipo A"]
    )

    valor_numerico: float = Field(
        ...,
        description="Valor numérico asociado",
        ge=0,
        le=10000,
        examples=[100.5, 250.75, 999.99]
    )

    activo: bool = Field(
        True,
        description="Indica si el elemento está activo",
        examples=[True, False]
    )

    categoria: str = Field(
        ...,
        description="Categoría del elemento",
        examples=["categoria-a", "categoria-b", "categoria-c"]
    )

class ElementoTipoACreate(ElementoTipoABase):
    """Esquema para crear elementos tipo A"""
    pass

class ElementoTipoAUpdate(BaseModel):
    """Esquema para actualizar elementos tipo A"""
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "nombre": "Nombre Actualizado",
                "descripcion": "Nueva descripción",
                "valor_numerico": 200.50,
                "activo": True
            }
        }
    )

    nombre: Optional[str] = Field(None, min_length=5, max_length=100)
    descripcion: Optional[str] = Field(None, max_length=500)
    valor_numerico: Optional[float] = Field(None, ge=0, le=10000)
    activo: Optional[bool] = None
    categoria: Optional[str] = None

class ElementoTipoAResponse(ElementoTipoABase):
    """Esquema de respuesta para elementos tipo A"""
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": 1,
                "codigo": "ELEM-001",
                "nombre": "Elemento Ejemplo",
                "descripcion": "Descripción del elemento",
                "valor_numerico": 150.75,
                "activo": True,
                "categoria": "categoria-a",
                "fecha_creacion": "2024-01-15T10:30:00",
                "fecha_actualizacion": "2024-01-15T10:30:00",
                "status": "activo"
            }
        }
    )

    id: int = Field(
        ...,
        description="ID único generado automáticamente",
        examples=[1, 2, 100]
    )

    fecha_creacion: datetime = Field(
        ...,
        description="Fecha y hora de creación",
        examples=["2024-01-15T10:30:00"]
    )

    fecha_actualizacion: datetime = Field(
        ...,
        description="Fecha y hora de última actualización",
        examples=["2024-01-15T14:45:00"]
    )

    status: StatusEnum = Field(
        ...,
        description="Estado actual del elemento",
        examples=["activo", "inactivo", "pendiente"]
    )

class ListaElementosResponse(BaseModel):
    """Respuesta para lista de elementos"""
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "elementos": [
                    {
                        "id": 1,
                        "codigo": "ELEM-001",
                        "nombre": "Elemento 1",
                        "valor_numerico": 100.0,
                        "activo": True,
                        "status": "activo"
                    }
                ],
                "total": 1,
                "pagina": 1,
                "por_pagina": 10
            }
        }
    )

    elementos: List[ElementoTipoAResponse] = Field(
        ...,
        description="Lista de elementos tipo A"
    )

    total: int = Field(
        ...,
        description="Total de elementos encontrados",
        examples=[25, 100, 500]
    )

    pagina: int = Field(
        ...,
        description="Página actual",
        examples=[1, 2, 5]
    )

    por_pagina: int = Field(
        ...,
        description="Elementos por página",
        examples=[10, 20, 50]
    )

class ErrorResponse(BaseModel):
    """Esquema estándar para respuestas de error"""
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "error": "ELEMENTO_NO_ENCONTRADO",
                "mensaje": "El elemento con ID 999 no fue encontrado",
                "codigo_http": 404,
                "timestamp": "2024-01-15T10:30:00"
            }
        }
    )

    error: str = Field(..., description="Código de error")
    mensaje: str = Field(..., description="Mensaje descriptivo del error")
    codigo_http: int = Field(..., description="Código HTTP del error")
    timestamp: datetime = Field(..., description="Momento del error")
```

### Paso 2: Descripciones Centralizadas

**Archivo: `app/docs/descriptions.py`**

````python
"""Descripciones centralizadas para la documentación API"""

# Descripciones de tags
TAGS_METADATA = [
    {
        "name": "elementos",
        "description": "Operaciones CRUD para elementos tipo A. "
                      "Permite crear, leer, actualizar y eliminar elementos genéricos.",
        "externalDocs": {
            "description": "Documentación externa",
            "url": "https://docs.empresa.com/api-tipo-a",
        },
    },
    {
        "name": "sistema",
        "description": "Endpoints relacionados con el estado del sistema y salud de la API.",
    },
    {
        "name": "reportes",
        "description": "Generación de reportes y estadísticas de elementos tipo A.",
    },
]

# Descripciones de endpoints
ENDPOINT_DESCRIPTIONS = {
    "crear_elemento": """
    ### Crear Nuevo Elemento Tipo A

    Crea un nuevo elemento en el sistema con las siguientes características:

    - **Código único**: Debe seguir el patrón XXXX-000000
    - **Validación automática**: Todos los campos son validados
    - **Respuesta completa**: Retorna el elemento creado con metadatos

    #### Ejemplo de uso:
    ```json
    {
        "codigo": "ELEM-001",
        "nombre": "Mi Elemento Tipo A",
        "descripcion": "Descripción detallada",
        "valor_numerico": 150.75,
        "categoria": "categoria-premium"
    }
    ```

    #### Validaciones:
    - El código debe ser único en el sistema
    - El nombre debe tener entre 5 y 100 caracteres
    - El valor numérico debe estar entre 0 y 10,000
    """,

    "obtener_elemento": """
    ### Obtener Elemento por ID

    Recupera un elemento específico usando su identificador único.

    #### Respuesta exitosa:
    - Retorna el elemento completo con metadatos
    - Incluye fechas de creación y actualización
    - Muestra el estado actual del elemento

    #### Casos de error:
    - **404**: Elemento no encontrado
    - **422**: ID inválido
    """,

    "listar_elementos": """
    ### Listar Elementos con Paginación

    Obtiene una lista paginada de elementos tipo A con filtros opcionales.

    #### Parámetros de filtrado:
    - **activo**: Filtrar por estado activo/inactivo
    - **categoria**: Filtrar por categoría específica
    - **buscar**: Búsqueda por nombre o descripción

    #### Paginación:
    - **pagina**: Número de página (default: 1)
    - **limite**: Elementos por página (default: 10, max: 100)

    #### Ordenamiento:
    - **orden_por**: Campo para ordenar (nombre, fecha_creacion, valor_numerico)
    - **direccion**: asc (ascendente) o desc (descendente)
    """,

    "actualizar_elemento": """
    ### Actualizar Elemento Existente

    Actualiza parcialmente un elemento existente. Solo los campos enviados serán modificados.

    #### Características:
    - **Actualización parcial**: Solo campos enviados son modificados
    - **Validación completa**: Todos los campos enviados son validados
    - **Timestamp automático**: Se actualiza fecha_actualizacion automáticamente

    #### Campos actualizables:
    - nombre, descripcion, valor_numerico, activo, categoria
    - El código e ID no pueden ser modificados
    """,

    "eliminar_elemento": """
    ### Eliminar Elemento

    Elimina permanentemente un elemento del sistema.

    ⚠️ **Advertencia**: Esta operación es irreversible.

    #### Validaciones:
    - El elemento debe existir
    - No debe tener dependencias activas
    - Requiere confirmación en producción
    """,
}

# Descripciones de respuestas comunes
RESPONSE_DESCRIPTIONS = {
    200: "Operación exitosa",
    201: "Elemento creado exitosamente",
    204: "Elemento eliminado exitosamente",
    400: "Solicitud inválida - Error en los datos enviados",
    404: "Elemento no encontrado",
    422: "Error de validación - Datos no cumplen con los esquemas",
    500: "Error interno del servidor",
}

# Ejemplos de responses
RESPONSE_EXAMPLES = {
    "elemento_creado": {
        "summary": "Elemento creado exitosamente",
        "description": "Ejemplo de respuesta cuando se crea un nuevo elemento",
        "value": {
            "id": 1,
            "codigo": "ELEM-001",
            "nombre": "Elemento Ejemplo Tipo A",
            "descripcion": "Descripción completa del elemento",
            "valor_numerico": 150.75,
            "activo": True,
            "categoria": "categoria-premium",
            "fecha_creacion": "2024-01-15T10:30:00",
            "fecha_actualizacion": "2024-01-15T10:30:00",
            "status": "activo"
        }
    },

    "lista_elementos": {
        "summary": "Lista de elementos paginada",
        "description": "Ejemplo de respuesta con lista paginada",
        "value": {
            "elementos": [
                {
                    "id": 1,
                    "codigo": "ELEM-001",
                    "nombre": "Elemento 1",
                    "valor_numerico": 100.0,
                    "activo": True,
                    "status": "activo"
                },
                {
                    "id": 2,
                    "codigo": "ELEM-002",
                    "nombre": "Elemento 2",
                    "valor_numerico": 200.0,
                    "activo": False,
                    "status": "inactivo"
                }
            ],
            "total": 2,
            "pagina": 1,
            "por_pagina": 10
        }
    },

    "error_no_encontrado": {
        "summary": "Elemento no encontrado",
        "description": "Error cuando se busca un elemento que no existe",
        "value": {
            "error": "ELEMENTO_NO_ENCONTRADO",
            "mensaje": "El elemento con ID 999 no fue encontrado",
            "codigo_http": 404,
            "timestamp": "2024-01-15T10:30:00"
        }
    },

    "error_validacion": {
        "summary": "Error de validación",
        "description": "Error cuando los datos no cumplen las validaciones",
        "value": {
            "error": "VALIDACION_FALLIDA",
            "mensaje": "El código debe seguir el patrón XXXX-000000",
            "codigo_http": 422,
            "timestamp": "2024-01-15T10:30:00"
        }
    }
}
````

### Paso 3: Router con Documentación Avanzada

**Archivo: `app/routers/items.py`**

```python
from fastapi import APIRouter, HTTPException, Query, Path, Depends
from fastapi.responses import JSONResponse
from typing import Optional, List
from datetime import datetime

from ..models.schemas import (
    ElementoTipoACreate,
    ElementoTipoAUpdate,
    ElementoTipoAResponse,
    ListaElementosResponse,
    ErrorResponse,
    StatusEnum
)
from ..docs.descriptions import (
    ENDPOINT_DESCRIPTIONS,
    RESPONSE_DESCRIPTIONS,
    RESPONSE_EXAMPLES
)

router = APIRouter(
    prefix="/elementos",
    tags=["elementos"],
    responses={
        404: {
            "model": ErrorResponse,
            "description": RESPONSE_DESCRIPTIONS[404],
            "content": {
                "application/json": {
                    "examples": {
                        "no_encontrado": RESPONSE_EXAMPLES["error_no_encontrado"]
                    }
                }
            }
        },
        422: {
            "model": ErrorResponse,
            "description": RESPONSE_DESCRIPTIONS[422],
            "content": {
                "application/json": {
                    "examples": {
                        "validacion": RESPONSE_EXAMPLES["error_validacion"]
                    }
                }
            }
        }
    }
)

# Simulación de base de datos
elementos_db = []
contador_id = 1

@router.post(
    "/",
    response_model=ElementoTipoAResponse,
    status_code=201,
    summary="Crear nuevo elemento tipo A",
    description=ENDPOINT_DESCRIPTIONS["crear_elemento"],
    response_description="Elemento creado exitosamente",
    responses={
        201: {
            "model": ElementoTipoAResponse,
            "description": RESPONSE_DESCRIPTIONS[201],
            "content": {
                "application/json": {
                    "examples": {
                        "creado": RESPONSE_EXAMPLES["elemento_creado"]
                    }
                }
            }
        }
    }
)
async def crear_elemento(elemento: ElementoTipoACreate):
    """
    Crear un nuevo elemento tipo A en el sistema.

    - **codigo**: Código único siguiendo patrón XXXX-000000
    - **nombre**: Nombre descriptivo (5-100 caracteres)
    - **valor_numerico**: Valor entre 0 y 10,000
    - **categoria**: Categoría del elemento
    """
    global contador_id

    # Verificar código único
    if any(e["codigo"] == elemento.codigo for e in elementos_db):
        raise HTTPException(
            status_code=400,
            detail={
                "error": "CODIGO_DUPLICADO",
                "mensaje": f"El código {elemento.codigo} ya existe",
                "codigo_http": 400,
                "timestamp": datetime.now()
            }
        )

    nuevo_elemento = {
        "id": contador_id,
        **elemento.model_dump(),
        "fecha_creacion": datetime.now(),
        "fecha_actualizacion": datetime.now(),
        "status": StatusEnum.ACTIVO
    }

    elementos_db.append(nuevo_elemento)
    contador_id += 1

    return ElementoTipoAResponse(**nuevo_elemento)

@router.get(
    "/",
    response_model=ListaElementosResponse,
    summary="Listar elementos con paginación y filtros",
    description=ENDPOINT_DESCRIPTIONS["listar_elementos"],
    responses={
        200: {
            "model": ListaElementosResponse,
            "description": RESPONSE_DESCRIPTIONS[200],
            "content": {
                "application/json": {
                    "examples": {
                        "lista": RESPONSE_EXAMPLES["lista_elementos"]
                    }
                }
            }
        }
    }
)
async def listar_elementos(
    pagina: int = Query(
        1,
        ge=1,
        description="Número de página",
        example=1
    ),
    limite: int = Query(
        10,
        ge=1,
        le=100,
        description="Elementos por página (máximo 100)",
        example=10
    ),
    activo: Optional[bool] = Query(
        None,
        description="Filtrar por estado activo/inactivo",
        example=True
    ),
    categoria: Optional[str] = Query(
        None,
        description="Filtrar por categoría específica",
        example="categoria-premium"
    ),
    buscar: Optional[str] = Query(
        None,
        min_length=3,
        description="Buscar en nombre o descripción",
        example="elemento"
    ),
    orden_por: str = Query(
        "fecha_creacion",
        regex="^(nombre|fecha_creacion|valor_numerico)$",
        description="Campo para ordenar",
        example="fecha_creacion"
    ),
    direccion: str = Query(
        "desc",
        regex="^(asc|desc)$",
        description="Dirección del ordenamiento",
        example="desc"
    )
):
    """
    Obtener lista paginada de elementos tipo A con filtros opcionales.

    Soporta filtrado por:
    - Estado activo/inactivo
    - Categoría específica
    - Búsqueda por texto en nombre/descripción

    Y ordenamiento por:
    - Nombre, fecha de creación, o valor numérico
    - Dirección ascendente o descendente
    """
    # Aplicar filtros
    elementos_filtrados = elementos_db.copy()

    if activo is not None:
        elementos_filtrados = [e for e in elementos_filtrados if e["activo"] == activo]

    if categoria:
        elementos_filtrados = [e for e in elementos_filtrados if e["categoria"] == categoria]

    if buscar:
        buscar_lower = buscar.lower()
        elementos_filtrados = [
            e for e in elementos_filtrados
            if buscar_lower in e["nombre"].lower() or
               (e.get("descripcion") and buscar_lower in e["descripcion"].lower())
        ]

    # Ordenamiento
    reverse_order = direccion == "desc"
    if orden_por == "nombre":
        elementos_filtrados.sort(key=lambda x: x["nombre"], reverse=reverse_order)
    elif orden_por == "valor_numerico":
        elementos_filtrados.sort(key=lambda x: x["valor_numerico"], reverse=reverse_order)
    else:  # fecha_creacion
        elementos_filtrados.sort(key=lambda x: x["fecha_creacion"], reverse=reverse_order)

    # Paginación
    total = len(elementos_filtrados)
    inicio = (pagina - 1) * limite
    fin = inicio + limite
    elementos_pagina = elementos_filtrados[inicio:fin]

    return ListaElementosResponse(
        elementos=[ElementoTipoAResponse(**e) for e in elementos_pagina],
        total=total,
        pagina=pagina,
        por_pagina=limite
    )

@router.get(
    "/{elemento_id}",
    response_model=ElementoTipoAResponse,
    summary="Obtener elemento por ID",
    description=ENDPOINT_DESCRIPTIONS["obtener_elemento"],
    responses={
        200: {
            "model": ElementoTipoAResponse,
            "description": RESPONSE_DESCRIPTIONS[200]
        }
    }
)
async def obtener_elemento(
    elemento_id: int = Path(
        ...,
        gt=0,
        description="ID único del elemento",
        example=1
    )
):
    """
    Obtener un elemento específico por su ID único.

    Retorna el elemento completo con todos sus metadatos incluyendo
    fechas de creación y actualización.
    """
    elemento = next((e for e in elementos_db if e["id"] == elemento_id), None)

    if not elemento:
        raise HTTPException(
            status_code=404,
            detail={
                "error": "ELEMENTO_NO_ENCONTRADO",
                "mensaje": f"El elemento con ID {elemento_id} no fue encontrado",
                "codigo_http": 404,
                "timestamp": datetime.now()
            }
        )

    return ElementoTipoAResponse(**elemento)

@router.put(
    "/{elemento_id}",
    response_model=ElementoTipoAResponse,
    summary="Actualizar elemento existente",
    description=ENDPOINT_DESCRIPTIONS["actualizar_elemento"],
    responses={
        200: {
            "model": ElementoTipoAResponse,
            "description": RESPONSE_DESCRIPTIONS[200]
        }
    }
)
async def actualizar_elemento(
    elemento_data: ElementoTipoAUpdate,
    elemento_id: int = Path(
        ...,
        gt=0,
        description="ID único del elemento a actualizar",
        example=1
    )
):
    """
    Actualizar un elemento existente de forma parcial.

    Solo los campos enviados en el request serán modificados.
    La fecha de actualización se actualiza automáticamente.
    """
    elemento_idx = next(
        (i for i, e in enumerate(elementos_db) if e["id"] == elemento_id),
        None
    )

    if elemento_idx is None:
        raise HTTPException(
            status_code=404,
            detail={
                "error": "ELEMENTO_NO_ENCONTRADO",
                "mensaje": f"El elemento con ID {elemento_id} no fue encontrado",
                "codigo_http": 404,
                "timestamp": datetime.now()
            }
        )

    # Actualizar solo campos enviados
    update_data = elemento_data.model_dump(exclude_unset=True)
    elementos_db[elemento_idx].update(update_data)
    elementos_db[elemento_idx]["fecha_actualizacion"] = datetime.now()

    return ElementoTipoAResponse(**elementos_db[elemento_idx])

@router.delete(
    "/{elemento_id}",
    status_code=204,
    summary="Eliminar elemento",
    description=ENDPOINT_DESCRIPTIONS["eliminar_elemento"],
    responses={
        204: {
            "description": RESPONSE_DESCRIPTIONS[204]
        }
    }
)
async def eliminar_elemento(
    elemento_id: int = Path(
        ...,
        gt=0,
        description="ID único del elemento a eliminar",
        example=1
    )
):
    """
    Eliminar permanentemente un elemento del sistema.

    ⚠️ **Advertencia**: Esta operación es irreversible.
    """
    elemento_idx = next(
        (i for i, e in enumerate(elementos_db) if e["id"] == elemento_id),
        None
    )

    if elemento_idx is None:
        raise HTTPException(
            status_code=404,
            detail={
                "error": "ELEMENTO_NO_ENCONTRADO",
                "mensaje": f"El elemento con ID {elemento_id} no fue encontrado",
                "codigo_http": 404,
                "timestamp": datetime.now()
            }
        )

    elementos_db.pop(elemento_idx)
    return JSONResponse(status_code=204, content=None)

# Endpoint adicional para estadísticas
@router.get(
    "/estadisticas/resumen",
    tags=["reportes"],
    summary="Obtener estadísticas generales",
    description="Obtiene un resumen estadístico de todos los elementos tipo A"
)
async def obtener_estadisticas():
    """
    Obtener estadísticas generales del sistema.

    Incluye conteos por estado, categoría y valores promedio.
    """
    if not elementos_db:
        return {
            "total_elementos": 0,
            "elementos_activos": 0,
            "elementos_inactivos": 0,
            "valor_promedio": 0,
            "categorias": {}
        }

    activos = sum(1 for e in elementos_db if e["activo"])
    valores = [e["valor_numerico"] for e in elementos_db]

    # Contar por categorías
    categorias = {}
    for elemento in elementos_db:
        cat = elemento["categoria"]
        categorias[cat] = categorias.get(cat, 0) + 1

    return {
        "total_elementos": len(elementos_db),
        "elementos_activos": activos,
        "elementos_inactivos": len(elementos_db) - activos,
        "valor_promedio": sum(valores) / len(valores),
        "valor_minimo": min(valores),
        "valor_maximo": max(valores),
        "categorias": categorias
    }
```

### Paso 4: Aplicación Principal con Configuración Avanzada

**Archivo: `app/main.py`**

```python
from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
from fastapi.openapi.docs import get_swagger_ui_html, get_redoc_html
from fastapi.openapi.utils import get_openapi
from fastapi.staticfiles import StaticFiles
import time
from datetime import datetime

from .routers import items
from .docs.descriptions import TAGS_METADATA

# Configuración avanzada de la aplicación
app = FastAPI(
    title="API Genérica Tipo A - Sistema Avanzado",
    description="""
    ## API Genérica para Elementos Tipo A

    Esta API proporciona funcionalidades completas para gestionar elementos genéricos tipo A.

    ### Características principales:

    * **CRUD Completo**: Crear, leer, actualizar y eliminar elementos
    * **Paginación**: Listado eficiente con paginación
    * **Filtrado**: Múltiples opciones de filtrado y búsqueda
    * **Validación**: Validación robusta con Pydantic
    * **Documentación**: Documentación interactiva completa
    * **Estándares**: Cumple con OpenAPI 3.0

    ### Tipos de datos soportados:

    La API trabaja con elementos genéricos que pueden representar:
    - **Tipo A**: Elementos con código alfanumérico
    - **Tipo B**: Elementos con valores numéricos
    - **Tipo C**: Elementos con categorización
    - **Tipo D**: Elementos con estados dinámicos

    ### Autenticación

    La API utiliza autenticación basada en tokens (en producción).
    Para desarrollo, no se requiere autenticación.

    ### Versionado

    Esta es la versión 2.0 de la API con soporte para:
    - Nuevos campos de metadatos
    - Mejores validaciones
    - Respuestas más descriptivas
    """,
    version="2.0.0",
    terms_of_service="https://empresa.com/terminos",
    contact={
        "name": "Equipo de Desarrollo API Tipo A",
        "url": "https://empresa.com/contacto",
        "email": "api-support@empresa.com",
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
        "identifier": "MIT",
    },
    openapi_tags=TAGS_METADATA,
    docs_url=None,  # Deshabilitamos para personalizar
    redoc_url=None,  # Deshabilitamos para personalizar
    openapi_url="/api/v2/openapi.json"
)

# Configuración de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://app.empresa.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Middleware de hosts confiables
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["localhost", "*.empresa.com"]
)

# Middleware personalizado para logging
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    response.headers["X-Timestamp"] = datetime.now().isoformat()
    return response

# Incluir routers
app.include_router(items.router, prefix="/api/v2")

# Endpoint de salud
@app.get(
    "/health",
    tags=["sistema"],
    summary="Verificar estado del sistema",
    description="Endpoint para verificar que la API está funcionando correctamente"
)
async def health_check():
    """
    Verificar estado de salud de la API.

    Retorna información básica sobre el estado del sistema.
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now(),
        "version": "2.0.0",
        "api_name": "API Genérica Tipo A"
    }

# Configuración personalizada de OpenAPI
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
        tags=app.openapi_tags,
        terms_of_service=app.terms_of_service,
        contact=app.contact,
        license_info=app.license_info,
    )

    # Personalizar esquema
    openapi_schema["info"]["x-logo"] = {
        "url": "https://empresa.com/logo-api.png"
    }

    # Agregar información de servidores
    openapi_schema["servers"] = [
        {
            "url": "http://localhost:8000",
            "description": "Servidor de desarrollo"
        },
        {
            "url": "https://api-staging.empresa.com",
            "description": "Servidor de staging"
        },
        {
            "url": "https://api.empresa.com",
            "description": "Servidor de producción"
        }
    ]

    # Agregar esquemas de seguridad
    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
            "description": "Token JWT para autenticación"
        },
        "ApiKeyAuth": {
            "type": "apiKey",
            "in": "header",
            "name": "X-API-Key",
            "description": "API Key para autenticación"
        }
    }

    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

# Documentación personalizada
@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui_html():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} - Swagger UI",
        swagger_js_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js",
        swagger_css_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css",
        swagger_favicon_url="https://empresa.com/favicon.ico",
    )

@app.get("/redoc", include_in_schema=False)
async def redoc_html():
    return get_redoc_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} - ReDoc",
        redoc_js_url="https://cdn.jsdelivr.net/npm/redoc@2.0.0/bundles/redoc.standalone.js",
        redoc_favicon_url="https://empresa.com/favicon.ico",
    )

# Manejador de errores personalizado
@app.exception_handler(404)
async def not_found_handler(request: Request, exc):
    return JSONResponse(
        status_code=404,
        content={
            "error": "RECURSO_NO_ENCONTRADO",
            "mensaje": f"El recurso solicitado '{request.url.path}' no fue encontrado",
            "codigo_http": 404,
            "timestamp": datetime.now().isoformat(),
            "sugerencias": [
                "Verificar la URL solicitada",
                "Consultar la documentación en /docs",
                "Verificar la versión de la API"
            ]
        }
    )

@app.exception_handler(500)
async def internal_error_handler(request: Request, exc):
    return JSONResponse(
        status_code=500,
        content={
            "error": "ERROR_INTERNO_SERVIDOR",
            "mensaje": "Ocurrió un error interno en el servidor",
            "codigo_http": 500,
            "timestamp": datetime.now().isoformat(),
            "contacto": "api-support@empresa.com"
        }
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
```

## 🧪 Pruebas y Validación

### 1. Ejecutar la Aplicación

```bash
# Desde el directorio del proyecto
uvicorn app.main:app --reload --port 8000
```

### 2. Acceder a la Documentación

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/api/v2/openapi.json

### 3. Probar Endpoints

```bash
# Crear elemento
curl -X POST "http://localhost:8000/api/v2/elementos/" \
  -H "Content-Type: application/json" \
  -d '{
    "codigo": "ELEM-001",
    "nombre": "Elemento Tipo A",
    "descripcion": "Descripción del elemento",
    "valor_numerico": 150.75,
    "categoria": "categoria-premium"
  }'

# Listar elementos
curl "http://localhost:8000/api/v2/elementos/?pagina=1&limite=10"

# Obtener estadísticas
curl "http://localhost:8000/api/v2/elementos/estadisticas/resumen"
```

## 📊 Evaluación y Entregables

### Criterios de Evaluación

| Criterio                    | Puntos | Descripción                                   |
| --------------------------- | ------ | --------------------------------------------- |
| **Esquemas Pydantic**       | 25%    | Modelos completos con validaciones y ejemplos |
| **Documentación Endpoints** | 25%    | Descripciones detalladas y ejemplos           |
| **Configuración OpenAPI**   | 20%    | Metadatos y personalización avanzada          |
| **Funcionalidad API**       | 20%    | Endpoints funcionando correctamente           |
| **Mejores Prácticas**       | 10%    | Estructura, código limpio y estándares        |

### Entregables

1. **Código fuente completo** con estructura de proyecto
2. **Documentación generada** (capturas de Swagger UI/ReDoc)
3. **Ejemplos de uso** con curl o Postman
4. **README.md** con instrucciones de instalación y uso

## 🎯 Desafíos Adicionales

### Nivel Intermedio

- Agregar autenticación JWT a la documentación
- Implementar versionado de API con múltiples versiones
- Crear documentación en múltiples idiomas

### Nivel Avanzado

- Integrar con herramientas de generación de código cliente
- Implementar documentación automática desde comentarios de código
- Crear pipeline de validación de esquemas OpenAPI

## 📚 Recursos Adicionales

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [OpenAPI Specification](https://swagger.io/specification/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Swagger UI Configuration](https://swagger.io/docs/open-source-tools/swagger-ui/usage/configuration/)

---

**Nota**: Esta práctica es parte del sistema anti-copia con metodología genérica tipo A/B/C/D. Todo el contenido es aplicable a cualquier dominio específico asignado en la tabla administrativa.
