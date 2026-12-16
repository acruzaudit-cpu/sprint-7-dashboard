
import pandas as pd
import plotly.express as px
import streamlit as st

# Cargar los datos
car_data = pd.read_csv('vehicles_us.csv')

# Encabezado
st.header('Panel de anuncios de venta de vehículos')

st.write('Explora los datos de anuncios de vehículos usados.')

# Casillas de verificación
build_histogram = st.checkbox('Construir un histograma')
build_scatter = st.checkbox('Construir un gráfico de dispersión')

# Histograma
if build_histogram:
    st.write('Distribución del kilometraje de los vehículos')

    fig = px.histogram(
        car_data,
        x='odometer',
        title='Distribución del kilometraje'
    )

    st.plotly_chart(fig, use_container_width=True)

# Gráfico de dispersión
if build_scatter:
    st.write('Relación entre kilometraje y precio')

    fig = px.scatter(
        car_data,
        x='odometer',
        y='price',
        title='Relación entre kilometraje y precio'
    )

    st.plotly_chart(fig, use_container_width=True)

