import os
import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

# Configurações do banco
DB_USER = os.getenv("POSTGRES_USER", "default_user")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "default_pass")
DB_HOST = os.getenv("POSTGRES_HOST", "default_host")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")
DB_NAME = os.getenv("POSTGRES_DB", "default_db")

DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(DATABASE_URL)

st.title("Dashboard de Temperatura IoT")

try:
    avg_temp = pd.read_sql("SELECT * FROM avg_temp_by_room", engine)
    st.subheader("Média de temperatura por sala")
    fig1 = px.bar(avg_temp, x="room_id", y="avg_temp", color="avg_temp",
                  labels={"room_id": "Sala", "avg_temp": "Temperatura Média"})
    st.plotly_chart(fig1, use_container_width=True)

    daily_range = pd.read_sql("SELECT * FROM daily_temp_range", engine)
    st.subheader("Temperatura máxima e mínima por dia")
    fig2 = px.line(daily_range, x="day", y=["min_temp", "max_temp"],
                   labels={"value": "Temperatura", "day": "Dia"}, markers=True)
    st.plotly_chart(fig2, use_container_width=True)

    in_out_count = pd.read_sql("SELECT * FROM count_in_out", engine)
    st.subheader("Leituras internas vs externas")
    fig3 = px.pie(in_out_count, names="location_type", values="total",
                  title="Proporção Interna e Externa")
    st.plotly_chart(fig3, use_container_width=True)

except Exception as e:
    st.error(f"Erro ao carregar dados: {e}")

