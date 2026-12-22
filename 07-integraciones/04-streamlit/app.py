import streamlit as st
import plotly.express as px

st.title("Panel con Streamlit y Plotly")

df = px.data.gapminder()

anio = st.slider("Selecciona el año",
                  min_value=int(df["year"].min()),
                  max_value=int(df["year"].max()),
                  value=2007, step=5)

subset = df[df["year"] == anio]

fig = px.scatter(subset, x="gdpPercap", y="lifeExp",
                 size="pop", color="continent",
                 hover_name="country", log_x=True,
                 size_max=55,
                 title=f"Indicadores globales {anio}")

st.plotly_chart(fig, width="stretch")
