# Práctica 30: Code Quality & CI Básico - Ficha 3147246

## Objetivos de Aprendizaje

- Implementar herramientas de calidad de código en proyectos FastAPI
- Configurar integración continua básica con GitHub Actions
- Aplicar linting, formateo y análisis estático de código
- Establecer flujos de trabajo automatizados para validación de código

## Metodología Anti-Copia

Esta práctica utiliza **dominios específicos tipo A** asignados por ficha. Cada estudiante trabajará con su dominio único según la tabla de asignaciones administrativas.

## Prerrequisitos

- Tener completadas las prácticas 27-29
- Conocimientos básicos de Git y GitHub
- Proyecto FastAPI funcional con testing implementado

## Parte 1: Configuración de Herramientas de Calidad de Código

### 1.1 Configuración de Black (Formateo)

Crear archivo `pyproject.toml` en la raíz del proyecto:

```toml
[tool.black]
line-length = 88
target-version = ['py39']
include = '\.pyi?$'
extend-exclude = '''
/(
  migrations
  | .venv
  | venv
)/
'''
```

### 1.2 Configuración de isort (Imports)

Agregar a `pyproject.toml`:

```toml
[tool.isort]
profile = "black"
multi_line_output = 3
line_length = 88
known_first_party = ["app"]
```

### 1.3 Configuración de flake8 (Linting)

Crear archivo `.flake8`:

```ini
[flake8]
max-line-length = 88
extend-ignore = E203, W503
exclude =
    .git,
    __pycache__,
    .venv,
    venv,
    migrations
```

### 1.4 Instalación de Dependencias

Actualizar `requirements-dev.txt`:

```txt
# Herramientas de desarrollo existentes
pytest>=7.0.0
pytest-asyncio>=0.21.0
httpx>=0.24.0

# Nuevas herramientas de calidad
black>=23.0.0
isort>=5.12.0
flake8>=6.0.0
mypy>=1.0.0
bandit>=1.7.0
pre-commit>=3.0.0
```

## Parte 2: Scripts de Calidad de Código

### 2.1 Script de Formateo

Crear `scripts/format.sh`:

```bash
#!/bin/bash
echo "🎨 Formateando código con Black..."
black app/ tests/

echo "📦 Organizando imports con isort..."
isort app/ tests/

echo "✅ Formateo completado"
```

### 2.2 Script de Linting

Crear `scripts/lint.sh`:

```bash
#!/bin/bash
echo "🔍 Ejecutando flake8..."
flake8 app/ tests/

echo "🔒 Ejecutando bandit (seguridad)..."
bandit -r app/

echo "🏷️  Ejecutando mypy (tipos)..."
mypy app/

echo "✅ Linting completado"
```

### 2.3 Script de Calidad Completa

Crear `scripts/quality.sh`:

```bash
#!/bin/bash
echo "🚀 Ejecutando revisión completa de calidad..."

# Formateo
./scripts/format.sh

# Linting
./scripts/lint.sh

# Tests
echo "🧪 Ejecutando tests..."
pytest tests/ -v --cov=app --cov-report=html

echo "✅ Revisión de calidad completada"
```

## Parte 3: Configuración de GitHub Actions

### 3.1 Workflow Básico de CI

Crear `.github/workflows/ci.yml`:

```yaml
name: CI Pipeline

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  quality:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.9, 3.10, 3.11]

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v4
        with:
          python-version: ${{ matrix.python-version }}

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install -r requirements-dev.txt

      - name: Format check with Black
        run: |
          black --check app/ tests/

      - name: Import sorting check with isort
        run: |
          isort --check-only app/ tests/

      - name: Lint with flake8
        run: |
          flake8 app/ tests/

      - name: Type checking with mypy
        run: |
          mypy app/

      - name: Security check with bandit
        run: |
          bandit -r app/

      - name: Run tests
        run: |
          pytest tests/ -v --cov=app --cov-report=xml

      - name: Upload coverage to Codecov
        uses: codecov/codecov-action@v3
        with:
          file: ./coverage.xml
          flags: unittests
          name: codecov-umbrella
```

### 3.2 Workflow de Deployment

Crear `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Production

on:
  push:
    branches: [main]
    tags: ['v*']

jobs:
  deploy:
    runs-on: ubuntu-latest
    needs: quality
    if: github.ref == 'refs/heads/main'

    steps:
      - uses: actions/checkout@v4

      - name: Deploy to staging
        run: |
          echo "🚀 Deploying to staging environment..."
          # Aquí irían los comandos específicos de deployment
          # para el dominio tipo A asignado

      - name: Health check
        run: |
          echo "🏥 Verificando health check del dominio tipo A..."
          # curl -f https://api-tipo-a-${{ secrets.DOMAIN_SUFFIX }}/health
```

## Parte 4: Pre-commit Hooks

### 4.1 Configuración de Pre-commit

Crear `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.7.0
    hooks:
      - id: black
        language_version: python3

  - repo: https://github.com/pycqa/isort
    rev: 5.12.0
    hooks:
      - id: isort

  - repo: https://github.com/pycqa/flake8
    rev: 6.0.0
    hooks:
      - id: flake8

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.5.0
    hooks:
      - id: mypy
        additional_dependencies: [types-all]

  - repo: https://github.com/pycqa/bandit
    rev: 1.7.5
    hooks:
      - id: bandit
        args: ['-c', 'pyproject.toml']

  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.4.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
```

### 4.2 Instalación de Pre-commit

```bash
# Instalar pre-commit hooks
pre-commit install

# Ejecutar en todos los archivos
pre-commit run --all-files
```

## Parte 5: Configuración de Calidad Específica por Dominio

### 5.1 Variables de Entorno para CI/CD

Crear `.env.ci` para dominios tipo A:

```env
# Configuración específica para dominios tipo A
API_HOST=api-tipo-a-${DOMAIN_SUFFIX}
DATABASE_URL=postgresql://user:pass@db-tipo-a-${DOMAIN_SUFFIX}/app
REDIS_URL=redis://cache-tipo-a-${DOMAIN_SUFFIX}:6379
ENVIRONMENT=ci
LOG_LEVEL=INFO
```

### 5.2 Configuración de Coverage

Crear `.coveragerc`:

```ini
[run]
source = app
omit =
    */venv/*
    */migrations/*
    */tests/*
    */conftest.py

[report]
exclude_lines =
    pragma: no cover
    def __repr__
    raise AssertionError
    raise NotImplementedError

[html]
directory = htmlcov
```

## Parte 6: Métricas y Badges

### 6.1 Badges para README

Agregar al `README.md`:

```markdown
# Mi API FastAPI - Dominio Tipo A

[![CI Pipeline](https://github.com/usuario/repositorio/workflows/CI%20Pipeline/badge.svg)](https://github.com/usuario/repositorio/actions)
[![Coverage](https://codecov.io/gh/usuario/repositorio/branch/main/graph/badge.svg)](https://codecov.io/gh/usuario/repositorio)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Security: bandit](https://img.shields.io/badge/security-bandit-green.svg)](https://github.com/PyCQA/bandit)
```

### 6.2 Configuración de Codecov

Crear `codecov.yml`:

```yaml
coverage:
  status:
    project:
      default:
        target: 80%
        threshold: 1%
    patch:
      default:
        target: 80%
        threshold: 1%

comment:
  layout: 'reach, diff, flags, files'
  behavior: default
  require_changes: false
```

## Parte 7: Documentación de Procesos

### 7.1 Guía de Contribución

Crear `CONTRIBUTING.md`:

```markdown
# Guía de Contribución - Dominio Tipo A

## Proceso de Desarrollo

1. **Crear rama feature**: `git checkout -b feature/nueva-funcionalidad`
2. **Desarrollar**: Implementar cambios siguiendo estándares
3. **Calidad**: Ejecutar `./scripts/quality.sh`
4. **Tests**: Asegurar cobertura > 80%
5. **Commit**: Usar conventional commits
6. **Push**: `git push origin feature/nueva-funcionalidad`
7. **PR**: Crear Pull Request con descripción detallada

## Estándares de Código

- **Formateo**: Black con líneas de 88 caracteres
- **Imports**: isort con perfil black
- **Linting**: flake8 con configuración del proyecto
- **Tipos**: mypy para verificación estática
- **Seguridad**: bandit para análisis de vulnerabilidades
- **Tests**: pytest con cobertura mínima 80%
```

## Ejercicios Prácticos

### Ejercicio 1: Configuración Inicial

1. Implementar todas las configuraciones de herramientas
2. Ejecutar formateo y linting en código existente
3. Corregir todos los issues encontrados
4. Documentar el proceso de configuración

### Ejercicio 2: GitHub Actions

1. Configurar workflows de CI/CD
2. Crear secrets necesarios para deployment
3. Probar pipeline con push a rama main
4. Verificar que todos los checks pasen

### Ejercicio 3: Pre-commit Hooks

1. Configurar e instalar pre-commit
2. Intentar commit con código mal formateado
3. Verificar que los hooks funcionen correctamente
4. Documentar el flujo de trabajo

### Ejercicio 4: Métricas de Calidad

1. Configurar codecov para el repositorio
2. Implementar badges en README
3. Alcanzar 90% de cobertura de código
4. Generar reporte de calidad completo

## Recursos Adicionales

### Documentación Oficial

- [Black Documentation](https://black.readthedocs.io/)
- [GitHub Actions](https://docs.github.com/en/actions)
- [Pre-commit Framework](https://pre-commit.com/)
- [Codecov Documentation](https://docs.codecov.com/)

### Herramientas Recomendadas

- **SonarQube**: Análisis estático avanzado
- **Dependabot**: Actualizaciones automáticas de dependencias
- **CodeClimate**: Métricas de calidad de código
- **Snyk**: Seguridad y vulnerabilidades

## Entregables

1. **Configuración completa** de herramientas de calidad
2. **Workflows de GitHub Actions** funcionando
3. **Pre-commit hooks** configurados e instalados
4. **Documentación** de procesos y estándares
5. **Métricas de calidad** implementadas y funcionando
6. **Reporte final** con análisis de calidad del proyecto

## Criterios de Evaluación

- ✅ Configuración correcta de todas las herramientas
- ✅ Pipeline de CI/CD funcionando sin errores
- ✅ Cobertura de código superior al 80%
- ✅ Cumplimiento de estándares de formateo y linting
- ✅ Documentación clara y completa
- ✅ Aplicación de buenas prácticas de seguridad

---

**Nota de Política Anti-Copia**: Esta práctica utiliza dominios específicos tipo A asignados según tabla administrativa. Cualquier duplicación de configuraciones entre estudiantes será detectada y penalizada según normativas académicas.
