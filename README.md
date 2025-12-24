# 🚕 Prueba Técnica

Este proyecto es una solución automatizada diseñada para ayudar a empresas de logística a monitorear su flota de vehículos de manera eficiente. A partir de grandes volúmenes de datos crudos (viajes de taxis en Nueva York), el sistema procesa la información para generar dos reportes clave que facilitan la toma de decisiones estratégicas
---

## 📋 ¿Qué hace esta herramienta?
El sistema transforma datos complejos en información lista para usar, enfocándose en dos áreas principales:

* **📍 Localización en Tiempo Real:** Identifica la última ubicación conocida de cada vehículo, permitiendo saber exactamente dónde terminó su jornada el último conductor

* **📊 Análisis de Demanda:** Genera un reporte de viajes por hora que ayuda a entender en qué momentos del día existe una mayor necesidad de vehículos en las calles.
---

## 🛠️ 1. Herramientas Elegidas
Se seleccionaron las siguientes tecnologías para garantizar un procesamiento eficiente, escalabilidad y facilidad de mantenimiento:

* **Python**: Es el lenguaje de programación principal utilizado para construir toda la lógica de automatización.
* **Pandas**: Es la herramienta central para la manipulación y análisis de datos. Se utiliza para cargar los archivos, renombrar columnas, filtrar información, agrupar datos por hora y exportar los resultados a CSV.
* **PyArrow**: Utilizada mediante import pyarrow.parquet as pq para inspeccionar el esquema del archivo Parquet antes de cargarlo, permitiendo validar qué columnas están disponibles.
* **VS Code**: Entorno de desarrollo (IDE) utilizado para la codificación, gestión de extensiones de Python y depuración.
* **OS (Standard Library)**: Se utiliza para la gestión del sistema de archivos, específicamente para crear la carpeta de salida (outputs) y manejar rutas de archivos de forma segura.

---

## 📂 Tecnologías de Datos

* **Formato Parquet:** Se utiliza como fuente de datos de entrada. Es un formato de almacenamiento columnar eficiente para procesar archivos masivos de manera rápida.
* **Formato CSV:** Es el formato elegido para las "Salidas Esperadas" (reportes finales), garantizando que los resultados sean fáciles de leer en cualquier hoja de cálculo.

---

## 📦 2. Instalación de Dependencias
Siga estos pasos para preparar su entorno de desarrollo local:

1. **Requisito previo**: Asegúrese de tener instalado Python 
2. **Instalación**: Ejecute el siguiente comando en su terminal para instalar las librerías necesarias:

```bash
pip install pandas pyarrow fastparquet 
```

## 🚀 Ejecución del Proyecto
Para procesar los datos y generar los reportes, asegúrate de estar en la carpeta raíz (Prueba-Tecnica) y ejecuta el siguiente comando en tu terminal:

```bash
python src/process_data.py 
