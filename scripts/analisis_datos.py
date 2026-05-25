
import pandas as pd
import matplotlib.pyplot as plt
import os

# Crear carpeta resultados si no existe
os.makedirs('resultados', exist_ok=True)

# Crear dataset de ventas simulado
data = {
    'fecha': ['2024-01-01','2024-01-02','2024-01-03','2024-02-01','2024-02-02','2024-03-01'],
    'producto': ['Laptop','Mouse','Laptop','Teclado','Mouse','Laptop'],
    'cantidad': [2, 5, 1, 3, 4, 2],
    'precio': [1500, 25, 1500, 45, 25, 1500]
}

df = pd.DataFrame(data)
df['fecha'] = pd.to_datetime(df['fecha'])
df['total'] = df['cantidad'] * df['precio']

# Calcular indicadores
print("=== ANÁLISIS DE VENTAS ===")
print(f"Ventas totales: ${df['total'].sum()}")
print(f"Producto más vendido: {df.groupby('producto')['cantidad'].sum().idxmax()}")
print(f"Ventas por mes:")
print(df.groupby(df['fecha'].dt.month)['total'].sum())

# Generar gráfico
df.groupby(df['fecha'].dt.month)['total'].sum().plot(kind='bar', title='Ventas por Mes')
plt.xlabel('Mes')
plt.ylabel('Total Ventas')
plt.tight_layout()
plt.savefig('resultados/grafico_ventas.png')
print("Gráfico guardado en resultados/")
