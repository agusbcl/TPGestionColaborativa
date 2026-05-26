
import pandas as pd
import matplotlib.pyplot as plt
import os

# Creamos la carpeta resultados si no existe
# Esto evita errores al guardar el gráfico
os.makedirs('resultados', exist_ok=True)

# Dataset simulado de ventas comerciales
# Contiene producto, cantidad vendida, precio unitario y fecha
data = {
    'fecha': ['2024-01-01','2024-01-02','2024-01-03','2024-02-01','2024-02-02','2024-03-01'],
    'producto': ['Laptop','Mouse','Laptop','Teclado','Mouse','Laptop'],
    'cantidad': [2, 5, 1, 3, 4, 2],
    'precio': [1500, 25, 1500, 45, 25, 1500]
}

df = pd.DataFrame(data)
# Convertimos la columna fecha a tipo datetime para poder agrupar por mes
df['fecha'] = pd.to_datetime(df['fecha'])
# Calculamos el total por venta (cantidad * precio unitario)
df['total'] = df['cantidad'] * df['precio']

# Indicadores principales del análisis
print("=== ANÁLISIS DE VENTAS ===")
# Suma total de todas las ventas del período
print(f"Ventas totales: ${df['total'].sum()}")
# Producto con mayor cantidad vendida acumulada
print(f"Producto más vendido: {df.groupby('producto')['cantidad'].sum().idxmax()}")
# Desglose de ventas agrupadas por número de mes
print(f"Ventas por mes:")
print(df.groupby(df['fecha'].dt.month)['total'].sum())

# Generamos gráfico de barras con evolución mensual de ventas
df.groupby(df['fecha'].dt.month)['total'].sum().plot(kind='bar', title='Ventas por Mes')
plt.xlabel('Mes')
plt.ylabel('Total Ventas ($)')
plt.tight_layout()
# Guardamos el gráfico en la carpeta resultados
plt.savefig('resultados/grafico_ventas.png')
print("Gráfico guardado en resultados/")
