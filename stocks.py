import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# Configuración de la página
st.set_page_config(page_title="Dashboard Financiero TSLA", layout="wide")

# --- PASO 1: CARGA DE DATOS ---
@st.cache_data
def load_data():
    # Cargamos el dataset principal
    try:
        df = pd.read_csv('TSLA.csv')
    except FileNotFoundError:
        return None

    # Aseguramos que la fecha sea de tipo datetime para los cálculos
    df['Date'] = pd.to_datetime(df['Date'])
    
    # Ordenamos por fecha ascendente para cálculos correctos
    df = df.sort_values('Date', ascending=True)
    return df

df = load_data()

if df is None:
    st.error("Por favor asegúrate de que el archivo 'TSLA.csv' esté en la misma carpeta.")
    st.stop()

# --- PASO 2: CREACIÓN DE COLUMNAS (Basado en tabla.csv) ---

# 1. Volatilidad Intradía (High - Low)
df['Volatilidad_Intradia'] = df['High'] - df['Low']

# 2. Dirección del Día (Open vs Close)
df['Direccion_Dia'] = np.where(df['Close'] >= df['Open'], 'Alcista', 'Bajista')

# 3. Retorno Logarítmico (Close(t) / Close(t-1))
# Usamos fillna(0) para evitar errores en la primera fila
df['Retorno_Logaritmico'] = np.log(df['Close'] / df['Close'].shift(1)).fillna(0)

# 4. Volumen en Dólares (Close * Volume)
df['Volumen_Dolares'] = df['Close'] * df['Volume']

# 5. Distancia al Máximo (Close vs High Histórico)
df['Maximo_Historico'] = df['High'].cummax()
df['Distancia_Maximo_Pct'] = ((df['Close'] - df['Maximo_Historico']) / df['Maximo_Historico']) * 100


# --- PASO 3: ESTRUCTURA DEL DASHBOARD ---

# A. Título Principal
st.title("⚡ Dashboard de Análisis Histórico: Tesla (TSLA)")
st.markdown("Visión completa del comportamiento bursátil, volatilidad y tendencias de volumen.")
st.markdown("---")

# B. Resumen Inicial (KPIs)
ultimo_precio = df['Close'].iloc[-1]
precio_maximo = df['High'].max()
total_volumen_usd = df['Volumen_Dolares'].sum()
promedio_volatilidad = df['Volatilidad_Intradia'].mean()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Último Precio de Cierre", f"${ultimo_precio:,.2f}")
with col2:
    st.metric("Máximo Histórico (ATH)", f"${precio_maximo:,.2f}")
with col3:
    st.metric("Volumen Total Movido", f"${total_volumen_usd/1e9:,.2f} B")
with col4:
    st.metric("Volatilidad Promedio", f"${promedio_volatilidad:,.2f}")

st.markdown("---")

# C. Visualizaciones (Cuadrícula 2x2)

# Gráfico 1: Evolución del Precio
fig_precio = px.line(df, x='Date', y='Close', title='Evolución del Precio de Cierre',
                     labels={'Close': 'Precio (USD)', 'Date': 'Fecha'})

# Gráfico 2: Distribución de Retornos
fig_retornos = px.histogram(df, x='Retorno_Logaritmico', nbins=50, 
                            title='Distribución de Retornos Logarítmicos',
                            labels={'Retorno_Logaritmico': 'Retorno Log'},
                            color_discrete_sequence=['#FF4B4B'])

# Gráfico 3: Volumen vs Precio
fig_scatter = px.scatter(df, x='Close', y='Volumen_Dolares', color='Direccion_Dia',
                         title='Relación Precio vs. Volumen en Dólares',
                         color_discrete_map={'Alcista': '#00CC96', 'Bajista': '#EF553B'})

# Gráfico 4: Volatilidad en el tiempo
fig_volatilidad = px.area(df, x='Date', y='Volatilidad_Intradia', 
                          title='Volatilidad Intradía en el Tiempo',
                          labels={'Volatilidad_Intradia': 'Rango Alto-Bajo ($)'})

# Layout 2x2
row1_col1, row1_col2 = st.columns(2)
row2_col1, row2_col2 = st.columns(2)

with row1_col1:
    st.plotly_chart(fig_precio, use_container_width=True)
with row1_col2:
    st.plotly_chart(fig_volatilidad, use_container_width=True)
with row2_col1:
    st.plotly_chart(fig_scatter, use_container_width=True)
with row2_col2:
    st.plotly_chart(fig_retornos, use_container_width=True)

# D. Dataset Final
st.subheader("📋 Dataset Detallado")
st.markdown("Datos ordenados por **Fecha más reciente**.")

# --- CAMBIO APLICADO AQUÍ ---
# Creamos una copia para visualización
df_display = df.sort_values('Date', ascending=False).copy()

# Convertimos la columna Date a formato string estricto (YYYY-MM-DD)
df_display['Date'] = df_display['Date'].dt.strftime('%Y-%m-%d')

st.dataframe(df_display, use_container_width=True)

# E. Análisis General
st.subheader("💡 Análisis Interpretativo")
st.info("""
**Interpretación para Principiantes:**

1.  **Tendencia de Precios:** El primer gráfico muestra la historia de la acción. Si la línea va hacia arriba a la derecha, la empresa ha ganado valor a largo plazo.
2.  **El "Nerviosismo" del Mercado (Volatilidad):** El gráfico de área muestra qué tanto varió el precio en un solo día. Picos altos significan días de mucha incertidumbre.
3.  **¿Quién ganó, Osos o Toros?:** En el gráfico de dispersión, los colores indican si el precio subió (Verde) o bajó (Rojo) en relación al volumen de dinero movido.
4.  **Riesgo (Retornos):** El histograma nos dice qué tan comunes son los días extremos. Si la "campana" es muy ancha, invertir en esta acción conlleva mayor riesgo diario.
""")