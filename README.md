# 📊 Data Validation & SQL Testing Suite

Este proyecto automatiza la auditoría de integridad de datos en bases de datos SQL utilizando **Python** y **Pandas**. 

## 🎯 Escenarios de Validación
- **Detección de Montos Negativos:** Regla de negocio que impide saldos inválidos.
- **Identificación de Duplicados:** Validación de integridad para evitar cargos dobles.
- **Consistencia de IDs:** Asegura que los registros pertenecen a usuarios válidos.

## 🛠️ Stack
- **Python** (Pandas para análisis de datos)
- **SQLite** (Motor de base de datos)
- **Pytest** (Framework de validación)

## 🚀 Cómo ejecutar
1. Generar base de datos de prueba: `python scripts/db_manager.py`
2. Ejecutar auditoría: `pytest -v`