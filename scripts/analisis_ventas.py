# Script de análisis de ventas
# Autor: Paco (P2) - Desarrollador Técnico

import pandas as pd
import matplotlib.pyplot as plt
import os

# Creamos la carpeta resultados si no existe
os.makedirs('resultados', exist_ok=True)

# Cargamos el dataset desde la carpeta /datos
df = pd.read_csv('datos/ventas.csv')

# Calculamos el total de ventas por fila (cantidad * precio)
# Esto nos permite saber cuánto se vendió en dinero por cada registro
df['total'] = df['cantidad'] * df['precio']

# INDICADOR 1: Ventas totales
ventas_totales = df['total'].sum()
print(f"💰 Ventas totales: ${ventas_totales}")

# INDICADOR 2: Producto más vendido (por cantidad)
producto_mas_vendido = df.groupby('producto')['cantidad'].sum().idxmax()
print(f"🏆 Producto más vendido: {producto_mas_vendido}")

# INDICADOR 3: Ventas por mes
df['fecha'] = pd.to_datetime(df['fecha'])
df['mes'] = df['fecha'].dt.to_period('M')
ventas_por_mes = df.groupby('mes')['total'].sum()
print(f"📅 Ventas por mes:\n{ventas_por_mes}")

# GRÁFICO: Evolución de ventas por mes
ventas_por_mes.plot(kind='bar', color='steelblue', figsize=(8,5))
plt.title('Evolución de Ventas por Mes')
plt.xlabel('Mes')
plt.ylabel('Total Ventas ($)')
plt.tight_layout()
plt.savefig('resultados/grafico_ventas.png')
plt.show()
print("✅ Gráfico guardado en /resultados")
