# Script de análisis de ventas
# Autor: Paco (P2) - Desarrollador Técnico
# Descripción: Este script carga un dataset de ventas simuladas, calcula
# indicadores clave de desempeño comercial y genera un gráfico de evolución
# mensual. Está diseñado para ejecutarse en Google Colab usando rutas relativas.

import pandas as pd          # Librería principal para manipulación de datos tabulares
import matplotlib.pyplot as plt  # Librería para generación de gráficos estadísticos
import os                    # Módulo estándar para interactuar con el sistema de archivos

# Creamos la carpeta /resultados si no existe.exist_ok=True evita que el script falle si la carpeta ya fue creada previamente, lo que garantiza que el código sea idempotente (se puede ejecutar múltiples veces sin errores).
os.makedirs('resultados', exist_ok=True)

# Cargamos el dataset desde la carpeta /datos usando una ruta relativa. El uso de rutas relativas (en lugar de rutas absolutas como /content/datos/...) es una buena práctica que garantiza la reproducibilidad del script en cualquier entorno, sin depender de la estructura de directorios de una máquina específica.
df = pd.read_csv('datos/ventas.csv')

# Calculamos el total de ventas por fila multiplicando cantidad por precio. Esto nos permite obtener el ingreso real por cada registro de venta, ya que el dataset almacena cantidad y precio de forma separada.El resultado se guarda como una nueva columna 'total' en el DataFrame, aprovechando la operación vectorizada de pandas (más eficiente que un bucle for).
df['total'] = df['cantidad'] * df['precio']

# INDICADOR 1: Ventas totales
# df['total'].sum() recorre toda la columna y acumula los valores. Usamos esta agregación para obtener la facturación global del período analizado.
ventas_totales = df['total'].sum()
print(f"Ventas totales: ${ventas_totales}")

# INDICADOR 2: Producto más vendido (por cantidad)
# groupby('producto') agrupa todas las filas que comparten el mismo producto. .sum() suma las cantidades vendidas dentro de cada grupo..idxmax() retorna el índice (nombre del producto) con el valor máximo,lo que nos permite identificar directamente el producto líder en volumen de ventas.
producto_mas_vendido = df.groupby('producto')['cantidad'].sum().idxmax()
print(f"Producto más vendido: {producto_mas_vendido}")

# INDICADOR 3: Ventas por mes
# Convertimos la columna 'fecha' a tipo datetime para poder operar sobre ella con funciones temporales. Sin esta conversión, pandas la trataría como texto.
df['fecha'] = pd.to_datetime(df['fecha'])

# dt.to_period('M') extrae el período mensual de cada fecha (ej: 2024-01). Esto nos permite agrupar registros que ocurrieron en el mismo mes, independientemente del día exacto de la venta.
df['mes'] = df['fecha'].dt.to_period('M')

# Agrupamos por mes y sumamos el total de ventas de cada período. El resultado es una Serie indexada por mes, útil tanto para imprimir como para graficar directamente con pandas.
ventas_por_mes = df.groupby('mes')['total'].sum()
print(f"Ventas por mes:\n{ventas_por_mes}")

# GRÁFICO: Evolución de ventas por mes
# Usamos el método .plot() integrado en pandas, que internamente utiliza matplotlib. kind='bar' es adecuado para comparar valores discretos por categoría (cada mes), a diferencia de un gráfico de líneas que se usa para tendencias continuas.
ventas_por_mes.plot(kind='bar', color='steelblue', figsize=(8, 5))

plt.title('Evolución de Ventas por Mes')
plt.xlabel('Mes')
plt.ylabel('Total Ventas ($)')

# tight_layout() ajusta automáticamente los márgenes del gráfico para evitar que las etiquetas del eje X queden cortadas, especialmente con etiquetas largas.
plt.tight_layout()

# Guardamos el gráfico como archivo PNG en /resultados antes de mostrarlo. Es importante llamar a savefig() ANTES de show(), ya que show() vacía el buffer de matplotlib y el archivo guardado quedaría en blanco.
plt.savefig('resultados/grafico_ventas.png')
plt.show()

print("Gráfico guardado en /resultados/grafico_ventas.png")
