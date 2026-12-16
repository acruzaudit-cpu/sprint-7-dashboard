# Sprint 7 – Dashboard de anuncios de vehículos

Descripción del proyecto

Este proyecto consiste en el desarrollo y despliegue de una aplicación web interactiva utilizando Python, Streamlit, Pandas y Plotly Express.

El objetivo es explorar y visualizar información de un conjunto de datos de anuncios de venta de vehículos mediante gráficos interactivos que faciliten la identificación de patrones y la comprensión de las características de los datos.

La aplicación permite al usuario consultar visualizaciones de manera sencilla, sin necesidad de ejecutar código Python directamente.

Funcionalidades

La aplicación incluye las siguientes funcionalidades:

Visualización de datos: carga y procesamiento del conjunto de datos vehicles_us.csv mediante Pandas.

Histograma: permite visualizar la distribución del kilometraje de los vehículos mediante un gráfico interactivo.

Gráfico de dispersión: permite explorar la relación entre variables del conjunto de datos mediante una visualización interactiva.

Interfaz web interactiva: permite generar los gráficos mediante controles disponibles en Streamlit.

Tecnologías utilizadas

Python

Pandas

Streamlit

Plotly Express

Jupyter Notebook

Estructura del proyecto

sprint-7-dashboard/
│
├── app.py
├── vehicles_us.csv
├── requirements.txt
├── README.md
│
└── notebooks/
    └── EDA.ipynb

Instalación y ejecución local

Clonar el repositorio:

git clone https://github.com/acruzaudit-cpu/sprint-7-dashboard.git

Acceder al directorio del proyecto:

cd sprint-7-dashboard

Crear y activar un entorno virtual:

python -m venv vehicles_env

En Windows:

vehicles_env\Scripts\activate

Instalar las dependencias:

pip install -r requirements.txt

Ejecutar la aplicación:

streamlit run app.py

Aplicación desplegada

La aplicación web está disponible públicamente en Render:

https://sprint-7-dashboard-alexis.onrender.com/

Autor

Proyecto desarrollado como parte del Sprint 7 del programa de análisis de datos.