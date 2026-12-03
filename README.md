# 🌍 Dashboard Interactivo: Actividad Sísmica Global (1965–2016)

[![Streamlit App](https://streamlit.io)](https://dashboard-sismos-unad-paulamartinez-ca3bwprtlmydxvnlumk7gd.streamlit.app/)

## Descripción del Proyecto
Este proyecto transforma el Análisis Exploratorio de Datos (EDA) realizado sobre la actividad sísmica global en un producto digital interactivo y accesible para audiencias no técnicas. A través de una interfaz web dinámica desarrollada en Python y Streamlit, cualquier usuario o tomador de decisiones puede filtrar, explorar y comprender el comportamiento histórico de los movimientos telúricos más relevantes del planeta sin necesidad de conocimientos en programación o estadística avanzada.

Para el desarrollo se utilizó el conjunto de datos **Significant Earthquakes 1965–2016**, provisto por el Servicio Geológico de Estados Unidos (USGS) a través de Kaggle, el cual recopila más de 23,400 registros georreferenciados de sismos con magnitud igual o superior a 5.5. Se eligió este dataset por su riqueza espacio-temporal y su valor práctico en áreas como la ingeniería civil, la geotecnia y la gestión del riesgo de desastres.

## 🔗 Enlace al Dashboard en Vivo
👉 **[Explorar Dashboard Interactivo en Streamlit Community Cloud](https://dashboard-sismos-unad-paulamartinez-ca3bwprtlmydxvnlumk7gd.streamlit.app/)**

## 📸 Vista Previa del Dashboard
![Captura del Dashboard Sísmico](captura_dashboard.png)

## 🔍 Hallazgos Principales del EDA
* **Estabilidad en la intensidad promedio:** A lo largo de cinco décadas (1965–2016), la magnitud promedio anual de los sismos significativos se mantiene estable alrededor de **5.88 grados**, demostrando que el aumento aparente en los reportes modernos responde a mejores redes de monitoreo y no a una mayor inestabilidad del planeta.
* **Independencia entre profundidad y magnitud:** No existe relación lineal entre la profundidad del hipocentro y la energía liberada; terremotos destructivos (magnitud > 7.0) ocurren tanto en zonas muy superficiales como a cientos de kilómetros bajo la corteza.
* **Concentración en bordes tectónicos y niveles superficiales:** La gran mayoría de los eventos se agrupan a lo largo de los límites de las placas tectónicas (como el Cinturón de Fuego del Pacífico) y a profundidades menores a **70 km**, que representan el mayor riesgo para la infraestructura civil.
* **Similitud en magnitud media por tipo de evento:** Mediante validación estadística (prueba t de Student), se comprobó que no hay diferencia significativa entre la magnitud promedio de terremotos naturales (5.88) y explosiones nucleares registradas (5.85), aunque solo los terremotos alcanzan picos extremos (hasta 9.1).

## 📁 Estructura del Repositorio
```text
├── app.py                  # Código principal de la aplicación en Streamlit
├── database.csv            # Dataset original del USGS (1965–2016)
├── requirements.txt        # Dependencias y librerías necesarias
├── captura_dashboard.png   # Evidencia visual del dashboard en ejecución
└── README.md               # Documentación general del proyecto
```
---
**Autora:** Paula Andrea Martínez Carvajal  
**Curso:** Programación para el Análisis de Datos (Código: 203008069) — Grupo 17  
**Universidad:** Universidad Nacional Abierta y a Distancia (UNAD) — ECBTI  
**Fecha:** Diciembre de 2026
