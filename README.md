# Regenerative Agriculture Dashboard — Week 1 Prototype

## What this does

- Simple FastAPI backend that accepts sensor data and returns a dashboard payload.
- Simple Vue 3 frontend that polls the dashboard and renders a D3 line chart + AI insight.
- Device simulator posts random sensor data to the backend.

## Run locally (Docker)

1. Build & start:
   ```bash
   docker-compose up --build
   ```
