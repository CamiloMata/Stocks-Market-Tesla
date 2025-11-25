# ⚡ Dashboard Financiero: Análisis Histórico de Tesla (TSLA)

Una aplicación web interactiva construida con **Streamlit** para analizar el comportamiento bursátil, la volatilidad y las tendencias de volumen de las acciones de Tesla.

Este dashboard procesa datos históricos, calcula métricas financieras clave y visualiza los resultados mediante gráficos interactivos de **Plotly**.

## 👁️ Vista Previa

![Demo del Dashboard](viewtesla.gif)


## 📋 Características Principales

* **KPIs en Tiempo Real:** Visualización rápida del último precio de cierre, máximo histórico (ATH), volumen total en USD y volatilidad promedio.
* **Ingeniería de Características:** Cálculo automático de nuevas columnas financieras:
    * *Volatilidad Intradía* (High - Low).
    * *Dirección del Día* (Alcista/Bajista).
    * *Retorno Logarítmico*.
    * *Distancia al Máximo Histórico*.
* **Visualizaciones Interactivas:**
    * Evolución del precio de cierre.
    * Histograma de distribución de retornos (Riesgo).
    * Scatter plot de Precio vs. Volumen (segmentado por dirección del día).
    * Gráfico de área de volatilidad histórica.
* **Explorador de Datos:** Tabla detallada con los datos procesados, ordenada por fecha reciente.

## 🛠️ Tecnologías Utilizadas

* [Python 3.8+](https://www.python.org/)
* [Streamlit](https://streamlit.io/) - Framework para la web app.
* [Pandas](https://pandas.pydata.org/) - Manipulación y limpieza de datos.
* [Plotly Express](https://plotly.com/python/plotly-express/) - Gráficos interactivos.
* [NumPy](https://numpy.org/) - Cálculos matemáticos vectorizados.

## 🚀 Instalación y Uso

### 1. Clonar el repositorio
```bash
git clone [https://github.com/tu-usuario/nombre-del-repo.git](https://github.com/tu-usuario/nombre-del-repo.git)
cd nombre-del-repo
2. Crear un entorno virtual (Opcional pero recomendado)Bashpython -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
3. Instalar dependenciasPuedes instalar las librerías necesarias ejecutando:Bashpip install streamlit pandas plotly numpy
4. Preparar los datos⚠️ Importante: El script requiere un archivo de datos para funcionar.Descarga los datos históricos de Tesla (por ejemplo, desde Yahoo Finance).Renombra el archivo a TSLA.csv.Asegúrate de que el archivo esté en la misma carpeta que stocks.py.El CSV debe contener al menos las siguientes columnas: Date, Open, High, Low, Close, Volume.5. Ejecutar la aplicaciónBashstreamlit run stocks.py
📊 Estructura del ProyectoPlaintext├── stocks.py          # Código principal de la aplicación Streamlit
├── TSLA.csv           # Dataset de entrada (No incluido en el repo por defecto)
├── README.md          # Documentación del proyecto
└── requirements.txt   # Lista de dependencias (opcional)
🧠 Lógica FinancieraEl script realiza los siguientes cálculos sobre el dataset original:MétricaFórmulaDescripciónVolatilidad Intradía$High - Low$Mide cuánto varió el precio dentro de un mismo día.Retorno Logarítmico$\ln(Close_t / Close_{t-1})$Una forma más precisa de medir el rendimiento diario para análisis estadístico.Volumen en Dólares$Close \times Volume$Estima la cantidad de dinero real movido en el día.Distancia a Máximos$(Close - ATH) / ATH$Porcentaje de caída respecto al precio más alto histórico hasta la fecha.🤝 ContribucionesLas contribuciones son bienvenidas. Por favor, abre un issue o envía un pull request para mejoras.📄 LicenciaEste proyecto está bajo la Licencia MIT - mira el archivo LICENSE para más detalles.
---

### Pasos siguientes recomendados:

1.  **Crea el archivo `requirements.txt`:** Para que otros instalen todo fácil, crea un archivo con este nombre y pega el siguiente contenido:
    ```text
    streamlit
    pandas
    plotly
    numpy
    ```
2.  **Sube una captura de pantalla:** Si ya ejecutaste el código, toma una captura de pantalla de tu dashboard, guarda la imagen en tu carpeta del proyecto (ej: `dashboard_preview.png`) y agrégala al README justo después del título usando:
    `![Vista Previa del Dashboard](dashboard_preview.png)`