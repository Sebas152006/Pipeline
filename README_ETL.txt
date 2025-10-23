# README - Proyecto ETL Pipeline de Ventas (SuperMart Colombia)

## Descripción del Proyecto

Este proyecto implementa un pipeline ETL (Extract, Transform, Load) en Python para la empresa ficticia SuperMart Colombia.  
El objetivo es transformar datos de ventas crudas en información lista para análisis, permitiendo generar reportes, métricas y visualizaciones útiles para la toma de decisiones.

El proceso incluye:

1. Extracción de archivos CSV con datos de ventas, productos y tiendas.  
2. Transformación de los datos (limpieza, validación, enriquecimiento y cálculo de métricas).  
3. Carga de los resultados en archivos optimizados para análisis.  
4. Generación automática de visualizaciones y un reporte ejecutivo.

## Tecnologías Utilizadas

- Python 3.8 o superior  
- Librerías principales:
  - pandas  
  - numpy  
  - matplotlib  
  - seaborn  
  - datetime (incluida por defecto en Python)

## Instalación de Dependencias

Antes de ejecutar el proyecto, asegúrese de tener Python instalado.  
Luego, abra una terminal en la carpeta del proyecto y ejecute:

pip install pandas numpy matplotlib seaborn

Si utiliza Jupyter Notebook, puede instalar las librerías directamente desde una celda:

!pip install pandas numpy matplotlib seaborn

Nota: Si su sistema operativo utiliza punto y coma (;) como separador, asegúrese de usar sep=';' al leer o guardar los archivos CSV.

## Ejecución del Pipeline

1. Coloque los archivos CSV originales dentro de la carpeta data/.
2. Abra una terminal en la carpeta del proyecto.
3. Ejecute el script principal con el siguiente comando:

python etl_pipeline.py

El programa generará:
- Archivos transformados y resumen en output/.
- Gráficos dentro de output/graficos/.
- Un reporte ejecutivo en texto (resumen_ejecutivo.txt).

## Visualizaciones Generadas

- Ventas totales por ciudad (ventas_por_ciudad.png)
- Distribución de ventas por categoría (ventas_por_categoria.png)
- Transacciones por día de la semana (transacciones_por_dia.png)
- Histograma de montos de venta (histograma_ventas.png)

## Descripción Técnica del Proceso

### 1. Extracción (E)

Se leen tres archivos CSV: ventas_crudas.csv, productos.csv y tiendas.csv.  
Se valida la existencia de los archivos y se muestran estadísticas básicas de carga.

Ejemplo de código:

ventas = pd.read_csv('data/ventas_crudas.csv', sep=';')
productos = pd.read_csv('data/productos.csv', sep=';')
tiendas = pd.read_csv('data/tiendas.csv', sep=';')

### 2. Transformación (T)

Limpieza:
- Unificación del formato de fechas con pd.to_datetime.
- Reemplazo de valores nulos en cliente_id por "CLIENTE_DESCONOCIDO".
- Eliminación de registros duplicados según order_id.

Cálculo:
- Creación de la columna venta_total = cantidad * precio_unitario.
- Clasificación de las ventas según monto (Baja, Media, Alta).

Enriquecimiento:
- Unión con tablas de productos y tiendas.
- Creación de columnas de tiempo (anio, mes, dia_semana).

Validación:
- Verificación de que las cantidades sean positivas y las fechas válidas.

### 3. Carga (L)

Se generan los siguientes archivos:
- Dataset limpio: output/dataset_transformado.csv
- DataMart agregado (por ciudad y categoría): output/datamart.csv
- Resumen ejecutivo: output/resumen_ejecutivo.txt

### 4. Análisis y Visualización

Se crean y guardan gráficos con las librerías matplotlib y seaborn.  
Cada gráfico se exporta automáticamente a la carpeta output/graficos/.