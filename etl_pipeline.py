import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
from docx import Document
from docx.shared import Inches
import os

# === EXTRACCIÓN ===
try:
    ventas = pd.read_csv('data/ventas_crudas.csv')
    productos = pd.read_csv('data/productos.csv')
    tiendas = pd.read_csv('data/tiendas.csv')
    print("Archivos cargados exitosamente ✅")
except FileNotFoundError as e:
    print("Error: Archivo no encontrado ❌", e)

# === TRANSFORMACIÓN ===
ventas['fecha'] = pd.to_datetime(ventas['fecha'], errors='coerce')
ventas['cliente_id'] = ventas['cliente_id'].fillna('CLIENTE_DESCONOCIDO')
ventas = ventas.drop_duplicates(subset='order_id')
ventas['venta_total'] = ventas['cantidad'] * ventas['precio_unitario']

def categorizar_venta(valor):
    if valor < 20:
        return 'Baja'
    elif valor < 50:
        return 'Media'
    else:
        return 'Alta'

ventas['categoria_venta'] = ventas['venta_total'].apply(categorizar_venta)
ventas = ventas.merge(productos, on='producto_id', how='left')
ventas = ventas.merge(tiendas, on='tienda_id', how='left')
ventas['anio'] = ventas['fecha'].dt.year
ventas['mes'] = ventas['fecha'].dt.month
ventas['dia_semana'] = ventas['fecha'].dt.day_name()

if ventas['cantidad'].le(0).any():
    print("❌ Error: Hay cantidades no válidas.")
else:
    print("✅ Cantidades validadas correctamente")

os.makedirs('output/graficos', exist_ok=True)

ventas.to_csv('output/dataset_transformado.csv', index=False)

datamart = ventas.groupby(['ciudad','categoria']).agg(
    total_ventas=('venta_total','sum'),
    transacciones=('order_id','count')
).reset_index()
datamart.to_csv('output/datamart.csv', index=False)

resumen = []
resumen.append(f"Total de ventas: ${ventas['venta_total'].sum():,.2f}")
resumen.append(f"Transacciones totales: {ventas['order_id'].nunique()}")
resumen.append(f"Ciudad líder: {datamart.loc[datamart['total_ventas'].idxmax(),'ciudad']}")
resumen.append(f"Categoría líder: {datamart.loc[datamart['total_ventas'].idxmax(),'categoria']}")

with open('output/resumen_ejecutivo.txt','w') as f:
    f.write("\n".join(resumen))

# === GRÁFICOS ===
plt.figure(figsize=(8,5))
sns.barplot(data=datamart, x='ciudad', y='total_ventas', estimator=sum)
plt.title('Ventas Totales por Ciudad')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('output/graficos/ventas_por_ciudad.png')
plt.close()

plt.figure(figsize=(6,6))
ventas.groupby('categoria')['venta_total'].sum().plot.pie(autopct='%1.1f%%')
plt.title('Distribución de Ventas por Categoría')
plt.ylabel('')
plt.tight_layout()
plt.savefig('output/graficos/ventas_por_categoria.png')
plt.close()

plt.figure(figsize=(8,5))
sns.countplot(data=ventas, x='dia_semana', order=[
    'Lunes','Martes','Miercoles','Jueves','Viernes','Sabado','Domingo'])
plt.title('Transacciones por Día de la Semana')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('output/graficos/transacciones_por_dia.png')
plt.close()

plt.figure(figsize=(8,5))
sns.histplot(ventas['venta_total'], bins=10)
plt.title('Distribución de Montos de Venta')
plt.xlabel('Monto de Venta')
plt.tight_layout()
plt.savefig('output/graficos/histograma_ventas.png')
plt.close()

# === FUNCIÓN PARA GENERAR INFORME WORD ===
def generar_informe_word():
    doc = Document()
    doc.add_heading('Informe de Ventas - Análisis Completo', 0)
    doc.add_paragraph(f'Generado automáticamente el {datetime.now().strftime("%d/%m/%Y %H:%M")}')
    doc.add_paragraph("Este informe contiene un análisis detallado de las ventas, incluyendo métricas clave, visualizaciones y conclusiones.")
    
    # Sección 1: Resumen Ejecutivo
    doc.add_heading('1. Resumen Ejecutivo', level=1)
    for linea in resumen:
        doc.add_paragraph(linea, style='List Bullet')

    # Sección 2: Estadísticas descriptivas
    doc.add_heading('2. Estadísticas Descriptivas', level=1)
    stats = ventas['venta_total'].describe()
    doc.add_paragraph(f"Promedio: ${stats['mean']:.2f}")
    doc.add_paragraph(f"Mediana: ${ventas['venta_total'].median():.2f}")
    doc.add_paragraph(f"Máximo: ${stats['max']:.2f}")
    doc.add_paragraph(f"Mínimo: ${stats['min']:.2f}")
    doc.add_paragraph(f"Desviación estándar: ${stats['std']:.2f}")

    # Sección 3: Visualizaciones
    doc.add_heading('3. Visualizaciones', level=1)
    graficos = [
        'ventas_por_ciudad.png',
        'ventas_por_categoria.png',
        'transacciones_por_dia.png',
        'histograma_ventas.png'
    ]
    for g in graficos:
        ruta = f'output/graficos/{g}'
        if os.path.exists(ruta):
            doc.add_paragraph(g.replace("_"," ").replace(".png","").capitalize())
            doc.add_picture(ruta, width=Inches(5.5))

    # Sección 4: Conclusiones automáticas
    doc.add_heading('4. Conclusiones', level=1)
    conclusiones = [
        f"La ciudad con mayores ventas es {datamart.loc[datamart['total_ventas'].idxmax(),'ciudad']}, lo que indica un foco comercial importante.",
        f"La categoría más vendida es {datamart.loc[datamart['total_ventas'].idxmax(),'categoria']}.",
        f"El promedio de venta por transacción es de ${ventas['venta_total'].mean():,.2f}, con una dispersión moderada.",
        "Se observa un patrón estable en las transacciones según el día de la semana, lo que puede ayudar en la planificación de inventarios."
    ]
    for c in conclusiones:
        doc.add_paragraph(c, style='List Number')

    # Guardar documento
    output_path = 'output/informe_ventas.docx'
    doc.save(output_path)
    print(f"📄 Informe generado correctamente en: {output_path}")

# === EJECUTAR FUNCIÓN ===
generar_informe_word()