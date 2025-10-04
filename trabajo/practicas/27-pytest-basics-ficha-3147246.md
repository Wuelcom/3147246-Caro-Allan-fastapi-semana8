# Práctica 27: Pytest y Testing Básico Genérico

## FICHA 3147246 - SEMANA 8 🧪

> **🛡️ POLÍTICA ANTI-COPIA APLICADA:** Esta práctica utiliza exclusivamente ejemplos genéricos tipo A/B/C/D para garantizar equidad educativa y prevenir copia. Ver: [Política de Equidad en Ejemplos](../../../_docs/POLITICA-EQUIDAD-EJEMPLOS.md)

---

## 🎯 **OBJETIVOS DE LA PRÁCTICA**

Al finalizar esta práctica, serás capaz de:

1. **Configurar pytest** para APIs genéricas con estructura profesional
2. **Crear fixtures reutilizables** para datos de prueba universales
3. **Implementar tests básicos** usando patrones estándar de la industria
4. **Establecer estructura de testing** escalable para tipos A/B/C/D

---

## 📋 **PREREQUISITOS**

- API FastAPI funcionando correctamente (Semanas 1-7)
- Modelos y endpoints implementados por tipo genérico
- Base de datos configurada (SQLite o PostgreSQL)
- Conocimientos básicos de Python testing

---

## 🔧 **CONFIGURACIÓN INICIAL**

### **1. Instalar dependencias de testing**

```bash
# Herramientas estándar de testing para FastAPI
pip install pytest
pip install pytest-cov
pip install pytest-asyncio
pip install httpx
pip install faker
```

### **2. Crear estructura de directorios**

```bash
# Estructura genérica de testing
mkdir tests
mkdir tests/test_tipo_a
mkdir tests/test_tipo_b
mkdir tests/test_tipo_c
mkdir tests/test_tipo_d
mkdir tests/utils
touch tests/__init__.py
touch tests/conftest.py
```

### **3. Configurar pytest.ini**

```ini
[tool:pytest]
# pytest.ini - Configuración estándar para APIs genéricas
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts =
    -v
    --strict-markers
    --strict-config
    --disable-warnings
    --tb=short
    --cov=app
    --cov-report=term-missing
    --cov-report=html:htmlcov
    --cov-fail-under=80

markers =
    unit: Tests unitarios genéricos
    integration: Tests de integración API
    tipo_a: Tests específicos gestión de datos
    tipo_b: Tests específicos programación temporal
    tipo_c: Tests específicos servicios usuario
    tipo_d: Tests específicos catálogo elementos
    auth: Tests de autenticación genérica
    slow: Tests que requieren más tiempo
```

---

## 🧪 **FIXTURES GENÉRICAS UNIVERSALES**

### **1. Configurar conftest.py base**

```python
# tests/conftest.py - Fixtures genéricas para todos los tipos
import pytest
import asyncio
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from faker import Faker

from app.main import app
from app.database import get_db, Base
from app.auth.auth_handler import create_access_token

# Configuración genérica de base de datos de prueba
SQLALCHEMY_DATABASE_URL_TEST = "sqlite:///./test_generic.db"

engine_test = create_engine(
    SQLALCHEMY_DATABASE_URL_TEST,
    connect_args={"check_same_thread": False}
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine_test
)

fake = Faker()

@pytest.fixture(scope="session")
def event_loop():
    """Configuración del loop de eventos para tests async"""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@pytest.fixture(scope="function")
def db_session():
    """Fixture de sesión de base de datos genérica"""
    # Crear tablas
    Base.metadata.create_all(bind=engine_test)

    # Crear sesión
    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()
        # Limpiar después de cada test
        Base.metadata.drop_all(bind=engine_test)

@pytest.fixture(scope="function")
def client(db_session):
    """Fixture de cliente de prueba genérico"""

    def override_get_db():
        try:
            yield db_session
        finally:
            db_session.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()

@pytest.fixture
def auth_headers():
    """Fixture para headers de autenticación genérica"""
    # Token genérico para tests
    token_data = {"sub": "usuario_test_generico"}
    token = create_access_token(token_data)

    return {"Authorization": f"Bearer {token}"}

@pytest.fixture
def sample_user_generic():
    """Fixture para usuario genérico de prueba"""
    return {
        "username": "usuario_generico_test",
        "email": "test@ejemplo.com",
        "password": "password123",
        "is_active": True
    }
```

### **2. Fixtures específicas por tipo genérico**

```python
# tests/conftest.py (continuación) - Fixtures por tipo

# ========================
# FIXTURES TIPO A - Gestión de Datos
# ========================

@pytest.fixture
def sample_entidad_tipo_a():
    """Fixture para entidad genérica tipo A"""
    return {
        "nombre": fake.company(),
        "descripcion": fake.text(max_nb_chars=200),
        "categoria": fake.random_element(["categoria_1", "categoria_2", "categoria_3"]),
        "estado": "activo",
        "fecha_registro": fake.date_time_this_year().isoformat(),
        "codigo": fake.uuid4(),
        "propiedades": {
            "propiedad_1": fake.word(),
            "propiedad_2": fake.random_int(1, 100),
            "propiedad_3": fake.boolean()
        }
    }

@pytest.fixture
def multiple_entidades_tipo_a():
    """Fixture para múltiples entidades tipo A"""
    return [
        {
            "nombre": fake.company(),
            "descripcion": fake.text(max_nb_chars=100),
            "categoria": "categoria_1",
            "estado": "activo"
        }
        for _ in range(5)
    ]

# ========================
# FIXTURES TIPO B - Programación Temporal
# ========================

@pytest.fixture
def sample_recurso_tipo_b():
    """Fixture para recurso programable genérico tipo B"""
    return {
        "nombre": fake.word() + "_recurso",
        "descripcion": fake.text(max_nb_chars=150),
        "capacidad": fake.random_int(1, 50),
        "disponible": True,
        "hora_inicio": "09:00",
        "hora_fin": "17:00",
        "dias_disponibles": ["lunes", "martes", "miercoles", "jueves", "viernes"],
        "duracion_minima": 30,
        "tipo_recurso": fake.random_element(["sala", "equipo", "servicio"])
    }

@pytest.fixture
def sample_reserva_tipo_b():
    """Fixture para reserva genérica tipo B"""
    return {
        "recurso_id": 1,
        "fecha_inicio": fake.future_datetime(end_date="+30d").isoformat(),
        "fecha_fin": fake.future_datetime(end_date="+30d").isoformat(),
        "descripcion": fake.text(max_nb_chars=100),
        "participantes": fake.random_int(1, 10),
        "estado": "confirmada"
    }

# ========================
# FIXTURES TIPO C - Servicios de Usuario
# ========================

@pytest.fixture
def sample_asignacion_tipo_c():
    """Fixture para asignación genérica tipo C"""
    return {
        "usuario_id": 1,
        "elemento_id": 1,
        "tipo_asignacion": fake.random_element(["temporal", "permanente", "condicional"]),
        "fecha_inicio": fake.date_time_this_year().isoformat(),
        "fecha_vencimiento": fake.future_datetime(end_date="+1y").isoformat(),
        "activo": True,
        "prioridad": fake.random_element(["alta", "media", "baja"]),
        "configuracion": {
            "notificaciones": True,
            "acceso_completo": fake.boolean(),
            "limite_uso": fake.random_int(1, 100)
        }
    }

@pytest.fixture
def sample_perfil_usuario_tipo_c():
    """Fixture para perfil de usuario genérico tipo C"""
    return {
        "nombre_completo": fake.name(),
        "telefono": fake.phone_number(),
        "direccion": fake.address(),
        "fecha_nacimiento": fake.date_of_birth().isoformat(),
        "preferencias": {
            "tema": fake.random_element(["claro", "oscuro"]),
            "idioma": fake.random_element(["es", "en"]),
            "notificaciones": True
        }
    }

# ========================
# FIXTURES TIPO D - Catálogo de Elementos
# ========================

@pytest.fixture
def sample_elemento_tipo_d():
    """Fixture para elemento de catálogo genérico tipo D"""
    return {
        "nombre": fake.word() + "_producto",
        "descripcion": fake.text(max_nb_chars=200),
        "categoria": fake.random_element(["electronica", "ropa", "hogar", "deportes"]),
        "precio": round(fake.random.uniform(10.0, 1000.0), 2),
        "stock": fake.random_int(0, 100),
        "sku": fake.uuid4()[:8].upper(),
        "dimensiones": {
            "largo": fake.random.uniform(1.0, 100.0),
            "ancho": fake.random.uniform(1.0, 100.0),
            "alto": fake.random.uniform(1.0, 100.0)
        },
        "peso": fake.random.uniform(0.1, 50.0),
        "disponible": True
    }

@pytest.fixture
def sample_transaccion_tipo_d():
    """Fixture para transacción genérica tipo D"""
    return {
        "elemento_id": 1,
        "cantidad": fake.random_int(1, 10),
        "tipo_transaccion": fake.random_element(["compra", "venta", "devolucion"]),
        "precio_unitario": round(fake.random.uniform(10.0, 500.0), 2),
        "fecha_transaccion": fake.date_time_this_year().isoformat(),
        "metodo_pago": fake.random_element(["efectivo", "tarjeta", "transferencia"]),
        "referencia": fake.uuid4()
    }

# ========================
# FIXTURES DE UTILIDAD GENÉRICA
# ========================

@pytest.fixture
def pagination_params():
    """Fixture para parámetros de paginación estándar"""
    return {
        "skip": 0,
        "limit": 10,
        "sort_by": "id",
        "sort_order": "asc"
    }

@pytest.fixture
def search_params():
    """Fixture para parámetros de búsqueda genérica"""
    return {
        "query": fake.word(),
        "filters": {
            "activo": True,
            "categoria": "test"
        }
    }
```

---

## 🧪 **TESTS BÁSICOS POR TIPO**

### **1. Tests genéricos Tipo A - Gestión de Datos**

```python
# tests/test_tipo_a/test_basic_tipo_a.py
import pytest
from fastapi import status

@pytest.mark.tipo_a
@pytest.mark.unit
class TestEntidadTipoA:
    """Tests básicos para gestión de datos genérica tipo A"""

    def test_crear_entidad_valida(self, client, sample_entidad_tipo_a, auth_headers):
        """Test crear entidad con datos válidos"""
        response = client.post(
            "/api/v1/entidades",
            json=sample_entidad_tipo_a,
            headers=auth_headers
        )

        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["nombre"] == sample_entidad_tipo_a["nombre"]
        assert data["categoria"] == sample_entidad_tipo_a["categoria"]
        assert "id" in data
        assert "fecha_creacion" in data

    def test_obtener_entidad_existente(self, client, auth_headers):
        """Test obtener entidad por ID existente"""
        # Primero crear una entidad
        create_data = {
            "nombre": "Entidad Test",
            "categoria": "test",
            "estado": "activo"
        }

        create_response = client.post(
            "/api/v1/entidades",
            json=create_data,
            headers=auth_headers
        )
        entidad_id = create_response.json()["id"]

        # Luego obtenerla
        response = client.get(f"/api/v1/entidades/{entidad_id}", headers=auth_headers)

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["id"] == entidad_id
        assert data["nombre"] == create_data["nombre"]

    def test_listar_entidades_con_paginacion(self, client, auth_headers, pagination_params):
        """Test listar entidades con paginación"""
        response = client.get(
            "/api/v1/entidades",
            params=pagination_params,
            headers=auth_headers
        )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert "items" in data
        assert "total" in data
        assert "page" in data
        assert isinstance(data["items"], list)

    def test_actualizar_entidad_existente(self, client, auth_headers):
        """Test actualizar entidad existente"""
        # Crear entidad
        create_data = {
            "nombre": "Entidad Original",
            "categoria": "original",
            "estado": "activo"
        }

        create_response = client.post(
            "/api/v1/entidades",
            json=create_data,
            headers=auth_headers
        )
        entidad_id = create_response.json()["id"]

        # Actualizar entidad
        update_data = {
            "nombre": "Entidad Actualizada",
            "categoria": "actualizada"
        }

        response = client.put(
            f"/api/v1/entidades/{entidad_id}",
            json=update_data,
            headers=auth_headers
        )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["nombre"] == update_data["nombre"]
        assert data["categoria"] == update_data["categoria"]

    def test_eliminar_entidad_existente(self, client, auth_headers):
        """Test eliminar entidad existente"""
        # Crear entidad
        create_data = {
            "nombre": "Entidad a Eliminar",
            "categoria": "temporal",
            "estado": "activo"
        }

        create_response = client.post(
            "/api/v1/entidades",
            json=create_data,
            headers=auth_headers
        )
        entidad_id = create_response.json()["id"]

        # Eliminar entidad
        response = client.delete(f"/api/v1/entidades/{entidad_id}", headers=auth_headers)

        assert response.status_code == status.HTTP_204_NO_CONTENT

        # Verificar que no existe
        get_response = client.get(f"/api/v1/entidades/{entidad_id}", headers=auth_headers)
        assert get_response.status_code == status.HTTP_404_NOT_FOUND

@pytest.mark.tipo_a
@pytest.mark.unit
class TestValidacionesTipoA:
    """Tests de validaciones para tipo A"""

    def test_crear_entidad_datos_invalidos(self, client, auth_headers):
        """Test crear entidad con datos inválidos"""
        invalid_data = {
            "nombre": "",  # Nombre vacío
            "categoria": "x" * 100,  # Categoría muy larga
            "estado": "estado_inexistente"  # Estado inválido
        }

        response = client.post(
            "/api/v1/entidades",
            json=invalid_data,
            headers=auth_headers
        )

        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
        errors = response.json()["detail"]
        assert any("nombre" in str(error) for error in errors)

    def test_obtener_entidad_inexistente(self, client, auth_headers):
        """Test obtener entidad con ID inexistente"""
        response = client.get("/api/v1/entidades/99999", headers=auth_headers)

        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert "no encontrada" in response.json()["detail"].lower()
```

### **2. Tests genéricos Tipo B - Programación Temporal**

```python
# tests/test_tipo_b/test_basic_tipo_b.py
import pytest
from datetime import datetime, timedelta
from fastapi import status

@pytest.mark.tipo_b
@pytest.mark.unit
class TestRecursoTipoB:
    """Tests básicos para programación temporal genérica tipo B"""

    def test_crear_recurso_programable(self, client, sample_recurso_tipo_b, auth_headers):
        """Test crear recurso programable válido"""
        response = client.post(
            "/api/v1/recursos",
            json=sample_recurso_tipo_b,
            headers=auth_headers
        )

        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["nombre"] == sample_recurso_tipo_b["nombre"]
        assert data["capacidad"] == sample_recurso_tipo_b["capacidad"]
        assert data["disponible"] == sample_recurso_tipo_b["disponible"]

    def test_consultar_disponibilidad_recurso(self, client, auth_headers):
        """Test consultar disponibilidad de recurso"""
        # Crear recurso
        recurso_data = {
            "nombre": "Recurso Test",
            "capacidad": 10,
            "disponible": True,
            "hora_inicio": "09:00",
            "hora_fin": "17:00"
        }

        create_response = client.post(
            "/api/v1/recursos",
            json=recurso_data,
            headers=auth_headers
        )
        recurso_id = create_response.json()["id"]

        # Consultar disponibilidad
        fecha_consulta = (datetime.now() + timedelta(days=1)).isoformat()
        response = client.get(
            f"/api/v1/recursos/{recurso_id}/disponibilidad",
            params={"fecha": fecha_consulta},
            headers=auth_headers
        )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert "disponible" in data
        assert "horarios_libres" in data

    def test_crear_reserva_valida(self, client, sample_reserva_tipo_b, auth_headers):
        """Test crear reserva válida"""
        # Crear recurso primero
        recurso_data = {
            "nombre": "Recurso para Reserva",
            "capacidad": 5,
            "disponible": True
        }

        recurso_response = client.post(
            "/api/v1/recursos",
            json=recurso_data,
            headers=auth_headers
        )
        recurso_id = recurso_response.json()["id"]

        # Crear reserva
        reserva_data = {**sample_reserva_tipo_b, "recurso_id": recurso_id}

        response = client.post(
            "/api/v1/reservas",
            json=reserva_data,
            headers=auth_headers
        )

        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["recurso_id"] == recurso_id
        assert data["estado"] == "confirmada"

@pytest.mark.tipo_b
@pytest.mark.integration
class TestConflictosReservasTipoB:
    """Tests de conflictos de reservas tipo B"""

    def test_reserva_conflicto_horario(self, client, auth_headers):
        """Test detectar conflicto de horarios en reservas"""
        # Crear recurso
        recurso_data = {
            "nombre": "Recurso Conflicto",
            "capacidad": 1,
            "disponible": True
        }

        recurso_response = client.post(
            "/api/v1/recursos",
            json=recurso_data,
            headers=auth_headers
        )
        recurso_id = recurso_response.json()["id"]

        # Primera reserva
        fecha_inicio = (datetime.now() + timedelta(days=1)).replace(hour=10, minute=0)
        fecha_fin = fecha_inicio + timedelta(hours=2)

        reserva1 = {
            "recurso_id": recurso_id,
            "fecha_inicio": fecha_inicio.isoformat(),
            "fecha_fin": fecha_fin.isoformat(),
            "descripcion": "Primera reserva"
        }

        response1 = client.post("/api/v1/reservas", json=reserva1, headers=auth_headers)
        assert response1.status_code == status.HTTP_201_CREATED

        # Segunda reserva con conflicto
        reserva2 = {
            "recurso_id": recurso_id,
            "fecha_inicio": (fecha_inicio + timedelta(hours=1)).isoformat(),
            "fecha_fin": (fecha_fin + timedelta(hours=1)).isoformat(),
            "descripcion": "Segunda reserva con conflicto"
        }

        response2 = client.post("/api/v1/reservas", json=reserva2, headers=auth_headers)
        assert response2.status_code == status.HTTP_409_CONFLICT
        assert "conflicto" in response2.json()["detail"].lower()
```

### **3. Tests de autenticación genérica**

```python
# tests/test_auth.py
import pytest
from fastapi import status

@pytest.mark.auth
@pytest.mark.unit
class TestAutenticacionGenerica:
    """Tests de autenticación genérica universal"""

    def test_login_credenciales_validas(self, client, sample_user_generic):
        """Test login con credenciales válidas"""
        # Crear usuario primero
        client.post("/api/v1/auth/register", json=sample_user_generic)

        # Intentar login
        login_data = {
            "username": sample_user_generic["username"],
            "password": sample_user_generic["password"]
        }

        response = client.post("/api/v1/auth/login", json=login_data)

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert "access_token" in data
        assert "token_type" in data
        assert data["token_type"] == "bearer"

    def test_login_credenciales_invalidas(self, client):
        """Test login con credenciales inválidas"""
        login_data = {
            "username": "usuario_inexistente",
            "password": "password_incorrecto"
        }

        response = client.post("/api/v1/auth/login", json=login_data)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED
        assert "incorrect" in response.json()["detail"].lower()

    def test_acceso_sin_token(self, client):
        """Test acceso a endpoint protegido sin token"""
        response = client.get("/api/v1/entidades")

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_acceso_token_invalido(self, client):
        """Test acceso con token inválido"""
        headers = {"Authorization": "Bearer token_invalido"}
        response = client.get("/api/v1/entidades", headers=headers)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED
```

---

## 📊 **UTILITIES DE TESTING**

### **1. Helpers genéricos**

```python
# tests/utils/test_helpers.py
from typing import Dict, Any, List
from fastapi.testclient import TestClient

class APITestHelper:
    """Helper genérico para testing de APIs"""

    def __init__(self, client: TestClient, auth_headers: Dict[str, str]):
        self.client = client
        self.auth_headers = auth_headers

    def create_and_get_id(self, endpoint: str, data: Dict[str, Any]) -> int:
        """Crear recurso y retornar ID"""
        response = self.client.post(endpoint, json=data, headers=self.auth_headers)
        assert response.status_code in [200, 201]
        return response.json()["id"]

    def assert_pagination_response(self, response_data: Dict[str, Any]):
        """Validar estructura de respuesta paginada"""
        assert "items" in response_data
        assert "total" in response_data
        assert "page" in response_data
        assert "limit" in response_data
        assert isinstance(response_data["items"], list)
        assert isinstance(response_data["total"], int)

    def assert_error_response(self, response_data: Dict[str, Any], error_code: str = None):
        """Validar estructura de respuesta de error"""
        assert "detail" in response_data
        if error_code:
            assert error_code in response_data.get("error_code", "")

    def create_multiple_resources(self, endpoint: str, data_list: List[Dict[str, Any]]) -> List[int]:
        """Crear múltiples recursos y retornar IDs"""
        ids = []
        for data in data_list:
            resource_id = self.create_and_get_id(endpoint, data)
            ids.append(resource_id)
        return ids

def assert_valid_datetime_format(datetime_string: str):
    """Validar formato de datetime ISO"""
    from datetime import datetime
    try:
        datetime.fromisoformat(datetime_string.replace('Z', '+00:00'))
        return True
    except ValueError:
        return False

def assert_response_schema(response_data: Dict[str, Any], required_fields: List[str]):
    """Validar que response contiene campos requeridos"""
    for field in required_fields:
        assert field in response_data, f"Campo requerido '{field}' no encontrado en response"

def generate_test_pagination_params():
    """Generar parámetros de paginación para tests"""
    return [
        {"skip": 0, "limit": 10},
        {"skip": 5, "limit": 5},
        {"skip": 0, "limit": 1},
        {"skip": 10, "limit": 10}
    ]
```

---

## 🏃‍♂️ **EJECUTAR TESTS**

### **1. Comandos básicos**

```bash
# Ejecutar todos los tests
pytest

# Ejecutar con coverage
pytest --cov=app --cov-report=html

# Ejecutar tests específicos por tipo
pytest -m tipo_a
pytest -m tipo_b
pytest -m auth

# Ejecutar tests específicos
pytest tests/test_tipo_a/test_basic_tipo_a.py

# Ejecutar con output verbose
pytest -v

# Ejecutar tests que fallan rápidamente
pytest -x

# Ejecutar tests en paralelo (instalar pytest-xdist)
pytest -n auto
```

### **2. Verificar coverage**

```bash
# Generar reporte HTML
pytest --cov=app --cov-report=html
# Ver en: htmlcov/index.html

# Mostrar líneas faltantes
pytest --cov=app --cov-report=term-missing

# Fallar si coverage < 80%
pytest --cov=app --cov-fail-under=80
```

---

## 📋 **ENTREGABLES**

### **1. Estructura de Testing Completa**

- `tests/conftest.py` - Fixtures genéricas universales
- `tests/test_auth.py` - Tests de autenticación genérica
- `tests/test_tipo_a/` - Tests específicos gestión de datos
- `tests/test_tipo_b/` - Tests específicos programación temporal
- `tests/utils/test_helpers.py` - Utilities genéricas de testing

### **2. Configuración de Testing**

```ini
# pytest.ini - Configuración final
[tool:pytest]
testpaths = tests
python_files = test_*.py
addopts =
    -v
    --cov=app
    --cov-report=term-missing
    --cov-report=html:htmlcov
    --cov-fail-under=80
    --strict-markers

markers =
    unit: Tests unitarios genéricos
    integration: Tests de integración
    tipo_a: Tests gestión de datos
    tipo_b: Tests programación temporal
    tipo_c: Tests servicios usuario
    tipo_d: Tests catálogo elementos
    auth: Tests de autenticación
    slow: Tests lentos
```

### **3. Métricas de Testing Objetivo**

- **Coverage total:** > 80%
- **Tests por tipo:** Mínimo 10 tests básicos por tipo A/B/C/D
- **Tests de autenticación:** Cobertura completa de flujos
- **Tests de validación:** Casos válidos e inválidos cubiertos

---

## ⚠️ **CONSIDERACIONES IMPORTANTES**

### **🔒 Metodología Anti-Copia**

- Todos los tests son genéricos y universales tipo A/B/C/D
- Las fixtures son reutilizables para cualquier dominio
- Los patrones de testing siguen estándares de la industria
- Los helpers son aplicables universalmente

### **💡 Mejores Prácticas Implementadas**

1. **Fixtures reutilizables** - Una vez definidas, uso universal
2. **Tests independientes** - Cada test es autosuficiente
3. **Datos realistas** - Usando Faker para datos convincentes
4. **Validaciones completas** - Status codes, schemas, y contenido
5. **Organización clara** - Estructura por tipos y funcionalidad

### **🚀 Próximos Pasos**

1. Implementa las fixtures según tu tipo (A/B/C/D)
2. Crea tests básicos para tus endpoints principales
3. Ejecuta tests y verifica coverage inicial
4. Refina tests basado en resultados obtenidos
5. Continúa con la Práctica 28 (Testing de APIs Completo)

---

**PRÁCTICA 27 COMPLETADA** ✅

Continúa con la [Práctica 28: Testing de APIs Completo](./28-api-testing-ficha-3147246.md)

---

**FICHA 3147246 - SEMANA 8: TESTING Y CALIDAD DE CÓDIGO**  
_Pytest y testing básico genérico - Metodología anti-copia equitativa_
