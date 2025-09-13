import os
import pandas as pd
from sqlalchemy import create_engine, text

# Configurações do banco
DB_USER = os.getenv("POSTGRES_USER", "default_user")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "default_pass")
DB_HOST = os.getenv("POSTGRES_HOST", "default_host")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")
DB_NAME = os.getenv("POSTGRES_DB", "default_db")

DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL, echo=False, future=True)

CSV_PATH = os.path.join(os.path.dirname(__file__), "../data/temperature.csv")
print(f"📂 Lendo CSV em: {CSV_PATH}")

df = pd.read_csv(CSV_PATH)
print(f"✅ Linhas lidas do CSV: {len(df)}")

df.columns = ["id", "room_id", "noted_date", "temperature", "location_type"]

df["noted_date"] = pd.to_datetime(df["noted_date"], errors="coerce")

df = df[df["noted_date"].notna()]
print(f"📊 Linhas com data válida: {len(df)}")

with engine.begin() as conn:
    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS temperature_readings (
            id TEXT PRIMARY KEY,
            room_id TEXT,
            noted_at TIMESTAMP,
            temperature INT,
            location_type TEXT
        )
    """))

    
    count_before = conn.execute(text("SELECT COUNT(*) FROM temperature_readings")).scalar()
    print(f"📊 Registros antes da inserção: {count_before}")
   
    records = df.rename(columns={"noted_date": "noted_at"}).to_dict(orient="records")

    insert_stmt = text("""
        INSERT INTO temperature_readings (id, room_id, noted_at, temperature, location_type)
        VALUES (:id, :room_id, :noted_at, :temperature, :location_type)
        ON CONFLICT DO NOTHING
    """)

    conn.execute(insert_stmt, records)

    count_after = conn.execute(text("SELECT COUNT(*) FROM temperature_readings")).scalar()
    print(f"📊 Registros após a inserção: {count_after}")
