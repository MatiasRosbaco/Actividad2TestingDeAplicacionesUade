# Proyecto CI/CD - Sistema de Descuentos

[![CI - Tests Automatizados](https://github.com/USUARIO/REPO/actions/workflows/ci.yml/badge.svg)](https://github.com/USUARIO/REPO/actions/workflows/ci.yml)

Trabajo práctico de Testing Automatizado e Integración Continua (CI/CD) usando **Python + pytest + GitHub Actions**.

## 🎯 Objetivo

Diseñar, automatizar y desplegar pruebas unitarias para una aplicación Python sencilla (sistema de descuentos) dentro de un pipeline de CI que se ejecuta automáticamente en cada `push`.

## 📂 Estructura del proyecto

```
proyecto-cicd/
├── .github/
│   └── workflows/
│       └── ci.yml              # Pipeline de GitHub Actions
├── app/
│   ├── __init__.py
│   └── descuentos.py           # Lógica de negocio
├── tests/
│   ├── __init__.py
│   └── test_descuentos.py      # Tests con pytest
├── docs/                       # Documentación y evidencias
├── main.py                     # Punto de entrada (demo)
├── pytest.ini                  # Configuración de pytest
├── requirements.txt            # Dependencias
├── .gitignore
└── README.md
```

## ▶️ Cómo correrlo localmente

```bash
# 1. Clonar el repo
git clone https://github.com/USUARIO/REPO.git
cd REPO

# 2. Crear venv (opcional pero recomendado)
python -m venv venv
source venv/bin/activate          # en Windows: venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Correr la demo
python main.py

# 5. Correr los tests
pytest -v

# 6. Generar reporte HTML
pytest --html=reports/report.html --self-contained-html
```

## 🧪 Casos de prueba

| Tipo | Test | Resultado esperado |
|------|------|--------------------|
| Exitoso | `calcular_descuento(100, 20)` | `80.0` |
| Exitoso | `aplicar_descuento_categoria(200, "vip")` | `150.0` |
| Error | `calcular_descuento(100, -5)` | `ValueError` |
| Error | `aplicar_descuento_categoria(100, "diamond")` | `ValueError` |
| Borde | `calcular_descuento(100, 100)` | `0.0` |
| Borde | `validar_cupon("")` | `False` |

En total se automatizan **20+ casos** distribuidos en 4 clases (`TestCasosExitosos`, `TestCasosDeError`, `TestCasosBorde` y un test parametrizado).

## 🔄 Pipeline CI

El workflow `.github/workflows/ci.yml` se dispara con:
- `push` a cualquier rama
- `pull_request` a `main` / `master`
- ejecución manual (`workflow_dispatch`)

Pasos:
1. Checkout
2. Setup Python 3.11
3. Instalación de dependencias
4. Ejecución de `pytest` con reporte HTML
5. Publicación del reporte como **artefacto** descargable

## 📄 Documentación

El informe completo en PDF se encuentra en `docs/Informe_TP_CICD.pdf`.

---
**Autor:** Mati  
**Materia:** Testing y Calidad de Software  
**Fecha:** 2026
