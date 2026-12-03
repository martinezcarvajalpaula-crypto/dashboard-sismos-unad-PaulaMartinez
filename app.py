import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Configuración general de la página
st.set_page_config(page_title="Monitor Sísmico Global (1965-2016)", layout="wide")

st.title("🌍 Actividad Sísmica Global (1965–2016)")
st.markdown("**Análisis interactivo de terremotos significativos registrados por el Servicio Geológico de EE. UU. (USGS)**")

# 2. Carga de datos con caché
@st.cache_data
def cargar_datos():
    df = pd.read_csv("database.csv")
    df["Date_Parsed"] = pd.to_datetime(df["Date"], errors="coerce", utc=True)
    df["Year"] = df["Date_Parsed"].dt.year
    return df

df = cargar_datos()

# 3. Sidebar - Filtros interactivos (1 categórica + 1 numérica)
with st.sidebar:
    st.header("🎛️ Filtros de Exploración")
    
    tipos_disponibles = df["Type"].dropna().unique().tolist()
    tipos_seleccionados = st.multiselect(
        "Tipo de evento:",
        options=tipos_disponibles,
        default=["Earthquake"]
    )
    
    mag_min, mag_max = float(df["Magnitude"].min()), float(df["Magnitude"].max())
    rango_magnitud = st.slider(
        "Rango de Magnitud:",
        min_value=mag_min,
        max_value=mag_max,
        value=(5.5, 9.1),
        step=0.1
    )

# Aplicar filtros
df_filtrado = df[
    (df["Type"].isin(tipos_seleccionados)) &
    (df["Magnitude"] >= rango_magnitud[0]) &
    (df["Magnitude"] <= rango_magnitud[1])
]

if df_filtrado.empty:
    st.warning("⚠️ No hay registros que coincidan con los filtros seleccionados. Ajusta el panel izquierdo.")
    st.stop()

# 4. Sección: Exploración de datos
st.header("1. Exploración de Datos")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total de Eventos", f"{len(df_filtrado):,}")
col2.metric("Magnitud Promedio", f"{df_filtrado['Magnitude'].mean():.2f}")
col3.metric("Desviación Estándar (Mag.)", f"{df_filtrado['Magnitude'].std():.2f}")
col4.metric("Profundidad Media (km)", f"{df_filtrado['Depth'].mean():.1f} km")

with st.expander("Ver tabla de registros filtrados"):
    st.dataframe(df_filtrado[["Date", "Time", "Type", "Magnitude", "Depth", "Latitude", "Longitude"]].head(100), use_container_width=True)

# 5. Sección: Visualizaciones (3 gráficos de Tarea 3 Parte 3 dinámicos)
st.header("2. Visualizaciones Interactivas")
graf1, graf2 = st.columns(2)

with graf1:
    st.subheader("Frecuencia por Tipo de Evento")
    fig1, ax1 = plt.subplots(figsize=(6, 4))
    sns.countplot(data=df_filtrado, x="Type", hue="Type", palette="viridis", legend=False, ax=ax1)
    ax1.set_xlabel("Tipo de Evento")
    ax1.set_ylabel("Cantidad de Registros")
    st.pyplot(fig1)

with graf2:
    st.subheader("Distribución de Magnitudes")
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    sns.boxplot(data=df_filtrado, x="Magnitude", color="salmon", ax=ax2)
    ax2.set_xlabel("Magnitud")
    st.pyplot(fig2)

st.subheader("Relación entre Profundidad y Magnitud")
fig3, ax3 = plt.subplots(figsize=(10, 4))
sns.scatterplot(data=df_filtrado, x="Depth", y="Magnitude", alpha=0.35, color="teal", edgecolor="none", ax=ax3)
ax3.set_xlabel("Profundidad del Hipocentro (km)")
ax3.set_ylabel("Magnitud Registrada")
st.pyplot(fig3)

# 6. Sección: Validación estadística (Lenguaje claro, sin jerga)
st.header("3. Validación Estadística")
st.info(
    "**¿Son más fuertes los terremotos naturales que las explosiones nucleares registradas?**\n\n"
    "Al comparar matemáticamente ambos grupos (con un nivel de confianza del 95%), "
    "descubrimos que **no existe una diferencia real en su intensidad promedio**: los terremotos naturales "
    "promedian **5.88** y las explosiones nucleares **5.85**. La pequeña variación observada se debe "
    "únicamente al azar de las mediciones, aunque los terremotos naturales sí alcanzan picos máximos "
    "mucho más destructivos (hasta 9.1)."
)

# 7. Sección: Hallazgos para audiencia no técnica (Componente 2)
st.header("4. Hallazgos Principales (Resumen Ejecutivo)")

st.markdown("""
### ¿Qué analicé?
Se estudiaron más de **23,400 registros históricos de movimientos sísmicos importantes** ocurridos en todo el planeta entre 1965 y 2016, recopilados por la red de monitoreo geológico de Estados Unidos. El análisis se centró en observar dónde ocurren estos eventos, qué tan profundos se originan y cuánta energía liberan.

### ¿Qué encontré?
1. **La intensidad promedio del planeta es estable:** Aunque cada año se registran eventos extremos, la fuerza promedio de los sismos importantes se ha mantenido constante durante cinco décadas (alrededor de 5.9 grados).
2. **La profundidad no determina la fuerza del sismo:** Un terremoto que ocurre muy cerca de la superficie puede ser igual de fuerte o débil que uno originado a cientos de kilómetros bajo tierra.
3. **Concentración geográfica:** La gran mayoría de los eventos ocurren en zonas muy específicas del planeta (los bordes de las placas tectónicas) y a profundidades menores a los 70 kilómetros.

### ¿Qué significa?
Que hoy escuchemos noticias sobre más terremotos no significa que la Tierra sea más inestable que hace 50 años, sino que contamos con mejores sensores para detectarlos. Además, el riesgo destructivo para las ciudades no depende de qué tan profundo nazca el sismo, sino de su cercanía a zonas pobladas y de la calidad de las construcciones.

### ¿Qué se recomendaría?
* **Priorizar normas de construcción sismorresistente** en las zonas costeras y limítrofes de placas tectónicas, ya que allí se concentra la mayor liberación de energía superficial.
* **Fortalecer los sistemas de alerta temprana** enfocados en sismos superficiales (menores a 70 km), que son los más frecuentes y los que generan mayor impacto en la infraestructura civil.
""")

# Dos visualizaciones en lenguaje no técnico para respaldar la narrativa
st.subheader("Evidencia Visual de los Hallazgos")
nar1, nar2 = st.columns(2)

with nar1:
    fig4, ax4 = plt.subplots(figsize=(6, 4))
    tendencia = df.groupby("Year")["Magnitude"].mean().reset_index()
    sns.lineplot(data=tendencia, x="Year", y="Magnitude", color="#1f77b4", ax=ax4)
    ax4.set_ylim(5.5, 6.3)
    ax4.set_title("La fuerza promedio de los sismos se mantiene estable")
    ax4.set_xlabel("Año")
    ax4.set_ylabel("Fuerza promedio del sismo")
    st.pyplot(fig4)

with nar2:
    fig5, ax5 = plt.subplots(figsize=(6, 4))
    muestra = df.sample(n=min(4000, len(df)), random_state=42)
    sns.scatterplot(data=muestra, x="Longitude", y="Latitude", hue="Magnitude", palette="magma", alpha=0.6, ax=ax5, legend=False)
    ax5.set_title("Los sismos se agrupan en los bordes de placas tectónicas")
    ax5.set_xlabel("Ubicación Este - Oeste (Longitud)")
    ax5.set_ylabel("Ubicación Norte - Sur (Latitud)")
    st.pyplot(fig5)
