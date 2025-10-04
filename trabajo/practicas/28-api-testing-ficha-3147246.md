# Práctica 28: Testing de APIs Completo

## FICHA 3147246 - SEMANA 8 🔍

> **🛡️ POLÍTICA ANTI-COPIA APLICADA:** Esta práctica utiliza exclusivamente ejemplos genéricos tipo A/B/C/D para garantizar equidad educativa y prevenir copia. Ver: [Política de Equidad en Ejemplos](../../../_docs/POLITICA-EQUIDAD-EJEMPLOS.md)

---

## 🎯 **OBJETIVOS DE LA PRÁCTICA**

Al finalizar esta práctica, serás capaz de:

1. **Implementar TestClient** para endpoints genéricos con cobertura completa
2. **Crear tests de autenticación** universales y robustos
3. **Desarrollar tests CRUD** completos para todos los tipos A/B/C/D
4. **Validar responses y status codes** según estándares de la industria

---

## 📋 **PREREQUISITOS**

- Práctica 27 completada (Pytest y Testing Básico)
- API FastAPI con endpoints implementados por tipo
- Sistema de autenticación funcionando
- Fixtures genéricas configuradas en conftest.py

---

## 🔧 **CONFIGURACIÓN AVANZADA DE TESTING**

### **1. Instalar dependencias adicionales**

```bash
# Herramientas avanzadas para testing de APIs
pip install pytest-mock
pip install pytest-benchmark
pip install pytest-html
pip install requests-mock
pip install factory-boy
```

### **2. Configurar TestClient avanzado**

```python
# tests/conftest.py (agregar configuraciones avanzadas)
import pytest
from fastapi.testclient import TestClient
from unittest.mock import Mock, patch
import json

@pytest.fixture(scope="function")
def client_with_db_rollback(db_session):
    """Cliente que hace rollback automático después de cada test"""

    def override_get_db():
        try:
            # Iniciar transacción
            transaction = db_session.begin()
            yield db_session
        finally:
            # Rollback automático
            transaction.rollback()
            db_session.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()

@pytest.fixture
def authenticated_client(client, sample_user_generic, auth_headers):
    """Cliente pre-autenticado para tests rápidos"""
    # Crear usuario si no existe
    client.post("/api/v1/auth/register", json=sample_user_generic)

    # Cliente con headers de autenticación automáticos
    class AuthenticatedClient:
        def __init__(self, base_client, headers):
            self.client = base_client
            self.headers = headers

        def get(self, url, **kwargs):
            kwargs.setdefault('headers', {}).update(self.headers)
            return self.client.get(url, **kwargs)

        def post(self, url, **kwargs):
            kwargs.setdefault('headers', {}).update(self.headers)
            return self.client.post(url, **kwargs)

        def put(self, url, **kwargs):
            kwargs.setdefault('headers', {}).update(self.headers)
            return self.client.put(url, **kwargs)

        def delete(self, url, **kwargs):
            kwargs.setdefault('headers', {}).update(self.headers)
            return self.client.delete(url, **kwargs)

    return AuthenticatedClient(client, auth_headers)

@pytest.fixture
def mock_external_api():
    """Mock para APIs externas durante testing"""
    with patch('app.external.api_client') as mock:
        mock.get_data.return_value = {"status": "success", "data": "mocked"}
        yield mock
```

---

## 🧪 **TESTS COMPLETOS POR TIPO**

### **1. Tests Avanzados Tipo A - Gestión de Datos**

```python
# tests/test_tipo_a/test_endpoints_tipo_a.py
import pytest
from fastapi import status
import json
from datetime import datetime, timedelta

@pytest.mark.tipo_a
@pytest.mark.integration
class TestEntidadesEndpointsTipoA:
    """Tests completos de endpoints para gestión de datos tipo A"""

    def test_crud_completo_entidad(self, authenticated_client, sample_entidad_tipo_a):
        """Test CRUD completo para entidad tipo A"""

        # CREATE - Crear entidad
        create_response = authenticated_client.post(
            "/api/v1/entidades",
            json=sample_entidad_tipo_a
        )
        assert create_response.status_code == status.HTTP_201_CREATED

        created_data = create_response.json()
        entidad_id = created_data["id"]

        # Validar datos de creación
        assert created_data["nombre"] == sample_entidad_tipo_a["nombre"]
        assert created_data["categoria"] == sample_entidad_tipo_a["categoria"]
        assert "fecha_creacion" in created_data
        assert "fecha_actualizacion" in created_data

        # READ - Obtener entidad individual
        read_response = authenticated_client.get(f"/api/v1/entidades/{entidad_id}")
        assert read_response.status_code == status.HTTP_200_OK

        read_data = read_response.json()
        assert read_data["id"] == entidad_id
        assert read_data["nombre"] == sample_entidad_tipo_a["nombre"]

        # UPDATE - Actualizar entidad
        update_data = {
            "nombre": "Entidad Actualizada",
            "categoria": "categoria_nueva",
            "propiedades": {
                "nueva_propiedad": "valor_actualizado"
            }
        }

        update_response = authenticated_client.put(
            f"/api/v1/entidades/{entidad_id}",
            json=update_data
        )
        assert update_response.status_code == status.HTTP_200_OK

        updated_data = update_response.json()
        assert updated_data["nombre"] == update_data["nombre"]
        assert updated_data["categoria"] == update_data["categoria"]
        assert updated_data["fecha_actualizacion"] != created_data["fecha_actualizacion"]

        # DELETE - Eliminar entidad
        delete_response = authenticated_client.delete(f"/api/v1/entidades/{entidad_id}")
        assert delete_response.status_code == status.HTTP_204_NO_CONTENT

        # Verificar eliminación
        verify_response = authenticated_client.get(f"/api/v1/entidades/{entidad_id}")
        assert verify_response.status_code == status.HTTP_404_NOT_FOUND

    def test_busqueda_avanzada_entidades(self, authenticated_client, multiple_entidades_tipo_a):
        """Test búsqueda avanzada con filtros múltiples"""

        # Crear múltiples entidades para búsqueda
        created_ids = []
        for entidad_data in multiple_entidades_tipo_a:
            response = authenticated_client.post("/api/v1/entidades", json=entidad_data)
            created_ids.append(response.json()["id"])

        # Búsqueda por categoría
        search_response = authenticated_client.get(
            "/api/v1/entidades/buscar",
            params={
                "categoria": "categoria_1",
                "activo": True,
                "limit": 10
            }
        )

        assert search_response.status_code == status.HTTP_200_OK
        search_data = search_response.json()

        assert "items" in search_data
        assert "total" in search_data
        assert "filtros_aplicados" in search_data
        assert len(search_data["items"]) > 0

        # Verificar que todos los resultados coinciden con filtros
        for item in search_data["items"]:
            assert item["categoria"] == "categoria_1"
            assert item["activo"] is True

    def test_paginacion_entidades(self, authenticated_client):
        """Test paginación completa con diferentes parámetros"""

        # Crear 25 entidades para testing de paginación
        for i in range(25):
            entidad_data = {
                "nombre": f"Entidad Paginación {i}",
                "categoria": f"categoria_{i % 3}",
                "estado": "activo"
            }
            authenticated_client.post("/api/v1/entidades", json=entidad_data)

        # Test página 1
        page1_response = authenticated_client.get(
            "/api/v1/entidades",
            params={"skip": 0, "limit": 10}
        )
        assert page1_response.status_code == status.HTTP_200_OK
        page1_data = page1_response.json()

        assert len(page1_data["items"]) == 10
        assert page1_data["total"] >= 25
        assert page1_data["page"] == 1
        assert page1_data["has_next"] is True

        # Test página 2
        page2_response = authenticated_client.get(
            "/api/v1/entidades",
            params={"skip": 10, "limit": 10}
        )
        assert page2_response.status_code == status.HTTP_200_OK
        page2_data = page2_response.json()

        assert len(page2_data["items"]) == 10
        assert page2_data["page"] == 2

        # Verificar que no hay duplicados entre páginas
        page1_ids = [item["id"] for item in page1_data["items"]]
        page2_ids = [item["id"] for item in page2_data["items"]]
        assert len(set(page1_ids) & set(page2_ids)) == 0

    def test_validaciones_negocio_tipo_a(self, authenticated_client):
        """Test validaciones específicas de negocio tipo A"""

        # Test código duplicado
        entidad_data1 = {
            "nombre": "Entidad Única 1",
            "categoria": "test",
            "codigo": "CODIGO_UNICO_001"
        }

        entidad_data2 = {
            "nombre": "Entidad Única 2",
            "categoria": "test",
            "codigo": "CODIGO_UNICO_001"  # Mismo código
        }

        # Primera entidad debe crearse correctamente
        response1 = authenticated_client.post("/api/v1/entidades", json=entidad_data1)
        assert response1.status_code == status.HTTP_201_CREATED

        # Segunda entidad debe fallar por código duplicado
        response2 = authenticated_client.post("/api/v1/entidades", json=entidad_data2)
        assert response2.status_code == status.HTTP_400_BAD_REQUEST
        assert "duplicado" in response2.json()["detail"].lower()

    def test_soft_delete_entidades(self, authenticated_client, sample_entidad_tipo_a):
        """Test eliminación suave (soft delete) de entidades"""

        # Crear entidad
        create_response = authenticated_client.post(
            "/api/v1/entidades",
            json=sample_entidad_tipo_a
        )
        entidad_id = create_response.json()["id"]

        # Soft delete
        delete_response = authenticated_client.delete(f"/api/v1/entidades/{entidad_id}")
        assert delete_response.status_code == status.HTTP_204_NO_CONTENT

        # Verificar que no aparece en listado normal
        list_response = authenticated_client.get("/api/v1/entidades")
        list_data = list_response.json()
        active_ids = [item["id"] for item in list_data["items"]]
        assert entidad_id not in active_ids

        # Verificar que aparece en listado con eliminados
        deleted_response = authenticated_client.get(
            "/api/v1/entidades",
            params={"incluir_eliminados": True}
        )
        deleted_data = deleted_response.json()
        all_ids = [item["id"] for item in deleted_data["items"]]
        assert entidad_id in all_ids

@pytest.mark.tipo_a
@pytest.mark.unit
class TestValidacionesTipoA:
    """Tests de validaciones para tipo A"""

    def test_validacion_campos_requeridos(self, authenticated_client):
        """Test validación de campos requeridos"""

        # Datos incompletos
        invalid_data = {
            "descripcion": "Entidad sin nombre",
            "categoria": "test"
            # Falta nombre requerido
        }

        response = authenticated_client.post("/api/v1/entidades", json=invalid_data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

        errors = response.json()["detail"]
        assert any("nombre" in str(error) for error in errors)

    def test_validacion_tipos_datos(self, authenticated_client):
        """Test validación de tipos de datos"""

        # Tipos incorrectos
        invalid_data = {
            "nombre": "Entidad Test",
            "categoria": "test",
            "activo": "no_boolean",  # Debe ser boolean
            "propiedades": "not_object"  # Debe ser objeto
        }

        response = authenticated_client.post("/api/v1/entidades", json=invalid_data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_validacion_longitud_campos(self, authenticated_client):
        """Test validación de longitud de campos"""

        # Nombre muy largo
        invalid_data = {
            "nombre": "x" * 300,  # Excede límite
            "categoria": "test",
            "descripcion": "x" * 2000  # Excede límite
        }

        response = authenticated_client.post("/api/v1/entidades", json=invalid_data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
```

### **2. Tests Avanzados Tipo B - Programación Temporal**

```python
# tests/test_tipo_b/test_endpoints_tipo_b.py
import pytest
from fastapi import status
from datetime import datetime, timedelta
import json

@pytest.mark.tipo_b
@pytest.mark.integration
class TestRecursosEndpointsTipoB:
    """Tests completos de endpoints para programación temporal tipo B"""

    def test_crud_completo_recurso(self, authenticated_client, sample_recurso_tipo_b):
        """Test CRUD completo para recurso programable tipo B"""

        # CREATE
        create_response = authenticated_client.post(
            "/api/v1/recursos",
            json=sample_recurso_tipo_b
        )
        assert create_response.status_code == status.HTTP_201_CREATED

        created_data = create_response.json()
        recurso_id = created_data["id"]

        # Validar estructura de respuesta
        assert created_data["nombre"] == sample_recurso_tipo_b["nombre"]
        assert created_data["capacidad"] == sample_recurso_tipo_b["capacidad"]
        assert "horarios_disponibles" in created_data

        # READ
        read_response = authenticated_client.get(f"/api/v1/recursos/{recurso_id}")
        assert read_response.status_code == status.HTTP_200_OK

        # UPDATE
        update_data = {
            "capacidad": 25,
            "hora_inicio": "08:00",
            "hora_fin": "18:00"
        }

        update_response = authenticated_client.put(
            f"/api/v1/recursos/{recurso_id}",
            json=update_data
        )
        assert update_response.status_code == status.HTTP_200_OK

        updated_data = update_response.json()
        assert updated_data["capacidad"] == 25

        # DELETE
        delete_response = authenticated_client.delete(f"/api/v1/recursos/{recurso_id}")
        assert delete_response.status_code == status.HTTP_204_NO_CONTENT

    def test_consultar_disponibilidad_completa(self, authenticated_client):
        """Test consulta completa de disponibilidad con múltiples escenarios"""

        # Crear recurso con horarios específicos
        recurso_data = {
            "nombre": "Sala de Reuniones Test",
            "capacidad": 12,
            "disponible": True,
            "hora_inicio": "09:00",
            "hora_fin": "17:00",
            "dias_disponibles": ["lunes", "martes", "miercoles", "jueves", "viernes"]
        }

        create_response = authenticated_client.post("/api/v1/recursos", json=recurso_data)
        recurso_id = create_response.json()["id"]

        # Consultar disponibilidad para fecha específica
        fecha_consulta = (datetime.now() + timedelta(days=1)).date().isoformat()

        disponibilidad_response = authenticated_client.get(
            f"/api/v1/recursos/{recurso_id}/disponibilidad",
            params={
                "fecha": fecha_consulta,
                "duracion": 120  # 2 horas
            }
        )

        assert disponibilidad_response.status_code == status.HTTP_200_OK
        disponibilidad_data = disponibilidad_response.json()

        # Validar estructura de respuesta
        assert "disponible" in disponibilidad_data
        assert "horarios_libres" in disponibilidad_data
        assert "capacidad_maxima" in disponibilidad_data
        assert isinstance(disponibilidad_data["horarios_libres"], list)

        # Cada horario libre debe tener estructura correcta
        for horario in disponibilidad_data["horarios_libres"]:
            assert "hora_inicio" in horario
            assert "hora_fin" in horario
            assert "duracion_disponible" in horario

    def test_reservas_con_conflictos(self, authenticated_client):
        """Test gestión completa de reservas con detección de conflictos"""

        # Crear recurso
        recurso_data = {
            "nombre": "Recurso Conflictos",
            "capacidad": 1,
            "disponible": True
        }

        recurso_response = authenticated_client.post("/api/v1/recursos", json=recurso_data)
        recurso_id = recurso_response.json()["id"]

        # Crear primera reserva
        fecha_base = datetime.now() + timedelta(days=1)
        fecha_inicio1 = fecha_base.replace(hour=10, minute=0, second=0, microsecond=0)
        fecha_fin1 = fecha_inicio1 + timedelta(hours=2)

        reserva1_data = {
            "recurso_id": recurso_id,
            "fecha_inicio": fecha_inicio1.isoformat(),
            "fecha_fin": fecha_fin1.isoformat(),
            "descripcion": "Primera reserva",
            "participantes": 1
        }

        reserva1_response = authenticated_client.post("/api/v1/reservas", json=reserva1_data)
        assert reserva1_response.status_code == status.HTTP_201_CREATED
        reserva1_id = reserva1_response.json()["id"]

        # Intentar reserva con conflicto total
        reserva2_data = {
            "recurso_id": recurso_id,
            "fecha_inicio": fecha_inicio1.isoformat(),
            "fecha_fin": fecha_fin1.isoformat(),
            "descripcion": "Reserva con conflicto total"
        }

        reserva2_response = authenticated_client.post("/api/v1/reservas", json=reserva2_data)
        assert reserva2_response.status_code == status.HTTP_409_CONFLICT

        # Intentar reserva con conflicto parcial
        fecha_inicio3 = fecha_inicio1 + timedelta(hours=1)
        fecha_fin3 = fecha_fin1 + timedelta(hours=1)

        reserva3_data = {
            "recurso_id": recurso_id,
            "fecha_inicio": fecha_inicio3.isoformat(),
            "fecha_fin": fecha_fin3.isoformat(),
            "descripcion": "Reserva con conflicto parcial"
        }

        reserva3_response = authenticated_client.post("/api/v1/reservas", json=reserva3_data)
        assert reserva3_response.status_code == status.HTTP_409_CONFLICT

        # Crear reserva sin conflicto
        fecha_inicio4 = fecha_fin1 + timedelta(hours=1)
        fecha_fin4 = fecha_inicio4 + timedelta(hours=1)

        reserva4_data = {
            "recurso_id": recurso_id,
            "fecha_inicio": fecha_inicio4.isoformat(),
            "fecha_fin": fecha_fin4.isoformat(),
            "descripcion": "Reserva sin conflicto"
        }

        reserva4_response = authenticated_client.post("/api/v1/reservas", json=reserva4_data)
        assert reserva4_response.status_code == status.HTTP_201_CREATED

    def test_cancelacion_y_modificacion_reservas(self, authenticated_client):
        """Test cancelación y modificación de reservas"""

        # Crear recurso y reserva
        recurso_data = {
            "nombre": "Recurso Modificaciones",
            "capacidad": 10,
            "disponible": True
        }

        recurso_response = authenticated_client.post("/api/v1/recursos", json=recurso_data)
        recurso_id = recurso_response.json()["id"]

        fecha_inicio = (datetime.now() + timedelta(days=2)).replace(hour=14, minute=0)
        fecha_fin = fecha_inicio + timedelta(hours=1)

        reserva_data = {
            "recurso_id": recurso_id,
            "fecha_inicio": fecha_inicio.isoformat(),
            "fecha_fin": fecha_fin.isoformat(),
            "descripcion": "Reserva para modificar"
        }

        reserva_response = authenticated_client.post("/api/v1/reservas", json=reserva_data)
        reserva_id = reserva_response.json()["id"]

        # Modificar reserva
        modificacion_data = {
            "fecha_inicio": (fecha_inicio + timedelta(hours=1)).isoformat(),
            "fecha_fin": (fecha_fin + timedelta(hours=1)).isoformat(),
            "descripcion": "Reserva modificada"
        }

        mod_response = authenticated_client.put(
            f"/api/v1/reservas/{reserva_id}",
            json=modificacion_data
        )
        assert mod_response.status_code == status.HTTP_200_OK

        # Cancelar reserva
        cancel_response = authenticated_client.patch(
            f"/api/v1/reservas/{reserva_id}/cancelar"
        )
        assert cancel_response.status_code == status.HTTP_200_OK

        # Verificar estado cancelado
        get_response = authenticated_client.get(f"/api/v1/reservas/{reserva_id}")
        assert get_response.json()["estado"] == "cancelada"

@pytest.mark.tipo_b
@pytest.mark.unit
class TestValidacionesTipoB:
    """Tests de validaciones para tipo B"""

    def test_validacion_horarios(self, authenticated_client):
        """Test validación de horarios lógicos"""

        # Hora fin anterior a hora inicio
        invalid_data = {
            "nombre": "Recurso Horarios Inválidos",
            "capacidad": 5,
            "hora_inicio": "17:00",
            "hora_fin": "09:00"  # Inválido
        }

        response = authenticated_client.post("/api/v1/recursos", json=invalid_data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_validacion_capacidad(self, authenticated_client):
        """Test validación de capacidad del recurso"""

        # Capacidad negativa
        invalid_data = {
            "nombre": "Recurso Capacidad Inválida",
            "capacidad": -5,
            "disponible": True
        }

        response = authenticated_client.post("/api/v1/recursos", json=invalid_data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_validacion_fechas_reserva(self, authenticated_client):
        """Test validación de fechas de reserva"""

        # Crear recurso válido primero
        recurso_data = {
            "nombre": "Recurso Fechas Test",
            "capacidad": 5,
            "disponible": True
        }

        recurso_response = authenticated_client.post("/api/v1/recursos", json=recurso_data)
        recurso_id = recurso_response.json()["id"]

        # Reserva en el pasado
        fecha_pasado = datetime.now() - timedelta(days=1)

        reserva_pasado = {
            "recurso_id": recurso_id,
            "fecha_inicio": fecha_pasado.isoformat(),
            "fecha_fin": (fecha_pasado + timedelta(hours=1)).isoformat(),
            "descripcion": "Reserva en el pasado"
        }

        response = authenticated_client.post("/api/v1/reservas", json=reserva_pasado)
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert "pasado" in response.json()["detail"].lower()
```

### **3. Tests de Autenticación Avanzada**

```python
# tests/test_auth_advanced.py
import pytest
from fastapi import status
from datetime import datetime, timedelta
import jwt

@pytest.mark.auth
@pytest.mark.integration
class TestAutenticacionAvanzada:
    """Tests avanzados de autenticación y autorización"""

    def test_registro_usuario_completo(self, client):
        """Test registro completo con validaciones"""

        user_data = {
            "username": "nuevo_usuario_test",
            "email": "nuevo@test.com",
            "password": "password_seguro_123",
            "nombre_completo": "Usuario de Prueba",
            "telefono": "+1234567890"
        }

        response = client.post("/api/v1/auth/register", json=user_data)
        assert response.status_code == status.HTTP_201_CREATED

        response_data = response.json()
        assert "id" in response_data
        assert response_data["username"] == user_data["username"]
        assert response_data["email"] == user_data["email"]
        assert "password" not in response_data  # No debe retornar password
        assert response_data["is_active"] is True

    def test_login_y_token_validation(self, client, sample_user_generic):
        """Test login y validación de token"""

        # Registrar usuario
        client.post("/api/v1/auth/register", json=sample_user_generic)

        # Login
        login_data = {
            "username": sample_user_generic["username"],
            "password": sample_user_generic["password"]
        }

        login_response = client.post("/api/v1/auth/login", json=login_data)
        assert login_response.status_code == status.HTTP_200_OK

        token_data = login_response.json()
        assert "access_token" in token_data
        assert "token_type" in token_data
        assert "expires_in" in token_data
        assert token_data["token_type"] == "bearer"

        # Validar token usando endpoint protegido
        headers = {"Authorization": f"Bearer {token_data['access_token']}"}

        profile_response = client.get("/api/v1/auth/me", headers=headers)
        assert profile_response.status_code == status.HTTP_200_OK

        profile_data = profile_response.json()
        assert profile_data["username"] == sample_user_generic["username"]

    def test_refresh_token(self, client, sample_user_generic):
        """Test refresh de token"""

        # Registrar y hacer login
        client.post("/api/v1/auth/register", json=sample_user_generic)

        login_response = client.post("/api/v1/auth/login", json={
            "username": sample_user_generic["username"],
            "password": sample_user_generic["password"]
        })

        original_token = login_response.json()["access_token"]

        # Refresh token
        headers = {"Authorization": f"Bearer {original_token}"}
        refresh_response = client.post("/api/v1/auth/refresh", headers=headers)

        assert refresh_response.status_code == status.HTTP_200_OK
        new_token_data = refresh_response.json()

        assert "access_token" in new_token_data
        assert new_token_data["access_token"] != original_token

    def test_logout_y_token_invalidation(self, client, sample_user_generic):
        """Test logout y invalidación de token"""

        # Registrar, login
        client.post("/api/v1/auth/register", json=sample_user_generic)

        login_response = client.post("/api/v1/auth/login", json={
            "username": sample_user_generic["username"],
            "password": sample_user_generic["password"]
        })

        token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}

        # Verificar token válido
        profile_response = client.get("/api/v1/auth/me", headers=headers)
        assert profile_response.status_code == status.HTTP_200_OK

        # Logout
        logout_response = client.post("/api/v1/auth/logout", headers=headers)
        assert logout_response.status_code == status.HTTP_200_OK

        # Verificar token invalidado
        profile_response2 = client.get("/api/v1/auth/me", headers=headers)
        assert profile_response2.status_code == status.HTTP_401_UNAUTHORIZED

    def test_acceso_roles_y_permisos(self, client):
        """Test control de acceso basado en roles"""

        # Crear usuario admin
        admin_user = {
            "username": "admin_test",
            "email": "admin@test.com",
            "password": "admin_password",
            "role": "admin"
        }

        # Crear usuario regular
        regular_user = {
            "username": "user_test",
            "email": "user@test.com",
            "password": "user_password",
            "role": "user"
        }

        # Registrar usuarios
        client.post("/api/v1/auth/register", json=admin_user)
        client.post("/api/v1/auth/register", json=regular_user)

        # Login como admin
        admin_login = client.post("/api/v1/auth/login", json={
            "username": admin_user["username"],
            "password": admin_user["password"]
        })
        admin_token = admin_login.json()["access_token"]
        admin_headers = {"Authorization": f"Bearer {admin_token}"}

        # Login como usuario regular
        user_login = client.post("/api/v1/auth/login", json={
            "username": regular_user["username"],
            "password": regular_user["password"]
        })
        user_token = user_login.json()["access_token"]
        user_headers = {"Authorization": f"Bearer {user_token}"}

        # Endpoint solo para admin
        admin_endpoint_response = client.get("/api/v1/admin/users", headers=admin_headers)
        assert admin_endpoint_response.status_code == status.HTTP_200_OK

        # Usuario regular no debe poder acceder
        user_admin_response = client.get("/api/v1/admin/users", headers=user_headers)
        assert user_admin_response.status_code == status.HTTP_403_FORBIDDEN

@pytest.mark.auth
@pytest.mark.unit
class TestValidacionesAuth:
    """Tests de validaciones de autenticación"""

    def test_validacion_email_duplicado(self, client):
        """Test validación de email duplicado"""

        user_data = {
            "username": "usuario1",
            "email": "duplicado@test.com",
            "password": "password123"
        }

        # Primer registro exitoso
        response1 = client.post("/api/v1/auth/register", json=user_data)
        assert response1.status_code == status.HTTP_201_CREATED

        # Segundo registro con mismo email debe fallar
        user_data2 = {
            "username": "usuario2",
            "email": "duplicado@test.com",  # Email duplicado
            "password": "password456"
        }

        response2 = client.post("/api/v1/auth/register", json=user_data2)
        assert response2.status_code == status.HTTP_400_BAD_REQUEST
        assert "email" in response2.json()["detail"].lower()

    def test_validacion_password_requirements(self, client):
        """Test validación de requisitos de password"""

        # Password muy corto
        weak_password_user = {
            "username": "weak_user",
            "email": "weak@test.com",
            "password": "123"  # Muy corto
        }

        response = client.post("/api/v1/auth/register", json=weak_password_user)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_intentos_login_fallidos(self, client, sample_user_generic):
        """Test manejo de intentos de login fallidos"""

        # Registrar usuario
        client.post("/api/v1/auth/register", json=sample_user_generic)

        # Múltiples intentos fallidos
        for _ in range(5):
            response = client.post("/api/v1/auth/login", json={
                "username": sample_user_generic["username"],
                "password": "password_incorrecto"
            })
            assert response.status_code == status.HTTP_401_UNAUTHORIZED

        # Después de muchos intentos fallidos, debería bloquearse temporalmente
        response = client.post("/api/v1/auth/login", json={
            "username": sample_user_generic["username"],
            "password": sample_user_generic["password"]  # Password correcto
        })

        # Dependiendo de la implementación, podría estar bloqueado
        assert response.status_code in [status.HTTP_200_OK, status.HTTP_429_TOO_MANY_REQUESTS]
```

---

## 📊 **TESTS DE PERFORMANCE Y CARGA**

### **1. Tests de performance básicos**

```python
# tests/test_performance.py
import pytest
import time
from concurrent.futures import ThreadPoolExecutor
import asyncio

@pytest.mark.slow
@pytest.mark.benchmark
class TestPerformanceAPI:
    """Tests básicos de performance para endpoints"""

    def test_response_time_endpoints(self, authenticated_client, benchmark):
        """Test tiempo de respuesta de endpoints principales"""

        def get_entidades():
            return authenticated_client.get("/api/v1/entidades")

        # Benchmark automático con pytest-benchmark
        response = benchmark(get_entidades)
        assert response.status_code == status.HTTP_200_OK

        # El benchmark automáticamente reportará estadísticas

    def test_concurrent_requests(self, authenticated_client):
        """Test manejo de requests concurrentes"""

        def make_request():
            response = authenticated_client.get("/api/v1/entidades")
            return response.status_code

        # Ejecutar 10 requests concurrentes
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(make_request) for _ in range(10)]
            results = [future.result() for future in futures]

        # Todos los requests deben ser exitosos
        assert all(status_code == 200 for status_code in results)

    def test_large_payload_handling(self, authenticated_client):
        """Test manejo de payloads grandes"""

        # Crear entidad con datos grandes
        large_data = {
            "nombre": "Entidad con datos grandes",
            "categoria": "test",
            "descripcion": "x" * 1000,  # 1KB de descripción
            "propiedades": {
                f"propiedad_{i}": f"valor_largo_{'x' * 100}"
                for i in range(50)  # 50 propiedades
            }
        }

        start_time = time.time()
        response = authenticated_client.post("/api/v1/entidades", json=large_data)
        end_time = time.time()

        assert response.status_code == status.HTTP_201_CREATED
        assert (end_time - start_time) < 5.0  # Menos de 5 segundos
```

---

## 📋 **ENTREGABLES**

### **1. Suite Completa de Tests**

- Tests CRUD completos para todos los tipos A/B/C/D
- Tests de autenticación y autorización avanzados
- Tests de validaciones de negocio
- Tests de manejo de errores
- Tests básicos de performance

### **2. Coverage Report**

```bash
# Generar reporte de coverage completo
pytest --cov=app --cov-report=html --cov-report=term-missing

# Objetivo: > 80% coverage total
# Objetivo: > 90% coverage en endpoints
# Objetivo: > 85% coverage en modelos
```

### **3. Métricas de Testing Objetivo**

- **Tests por tipo:** > 15 tests por tipo A/B/C/D
- **Endpoints coverage:** 100% endpoints principales testeados
- **Casos de error:** Principales códigos de error cubiertos
- **Validaciones:** Tests para todas las validaciones críticas

---

## ⚠️ **CONSIDERACIONES IMPORTANTES**

### **🔒 Metodología Anti-Copia**

- Todos los tests son genéricos y universales tipo A/B/C/D
- Los patrones de testing son aplicables a cualquier dominio
- Las validaciones siguen estándares de la industria
- Los tests de performance usan métricas objetivas estándar

### **💡 Mejores Prácticas Implementadas**

1. **Tests independientes** - Cada test es autosuficiente
2. **Setup/Teardown automático** - Usando fixtures y rollback
3. **Datos realistas** - Fixtures con datos convincentes
4. **Validaciones completas** - Status, headers, y contenido
5. **Performance baseline** - Tests básicos de rendimiento

### **🚀 Próximos Pasos**

1. Implementa tests CRUD para tu tipo específico (A/B/C/D)
2. Agrega tests de validaciones de negocio
3. Ejecuta suite completa y verifica coverage
4. Optimiza tests lentos si es necesario
5. Continúa con la Práctica 29 (Documentación Avanzada)

---

**PRÁCTICA 28 COMPLETADA** ✅

Continúa con la [Práctica 29: Documentación Avanzada](./29-advanced-docs-ficha-3147246.md)

---

**FICHA 3147246 - SEMANA 8: TESTING Y CALIDAD DE CÓDIGO**  
_Testing de APIs completo - Metodología anti-copia equitativa_
