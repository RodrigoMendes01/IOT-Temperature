# IoT Temperature Pipeline (Docker + PostgreSQL + Python + Streamlit)

Este projeto implementa um pequeno pipeline de dados para processar leituras de temperatura de dispositivos IoT a partir de um CSV, inserir no PostgreSQL (rodando em Docker) e visualizar com Streamlit + Plotly.

## Requisitos
- Python 3.11+
- Docker e Docker Compose

## Usando Docker (Banco + App)
1. Copie o arquivo de env de exemplo:
```bash
cp .env.example .env
```
2. Suba os serviços:
```bash
docker compose up --build
```
- PostgreSQL exposto em `localhost:5432`
- Streamlit em `http://localhost:8501`

O serviço `app` faz a ingestão do CSV automaticamente na inicialização e sobe o dashboard do Streamlit.

## CSV esperado
Colunas obrigatórias: `id`, `room_id`, `noted_date`, `temperature`, `location_type`
`noted_date` deve estar em formato ISO8601 (ex.: 2025-09-01 12:34:56)

## Views SQL criadas
1. **v_device_daily_avg**: Média diária de temperatura.
2. **v_device_last_seen**: Máxima e mínima por dia.
3. **v_zscore_outliers**: Contagem de leituras seja ela interna e externa.



