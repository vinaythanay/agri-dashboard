from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .ingest import router as ingest_router
from .dashboard import router as dashboard_router

app = FastAPI(title="Agri Dashboard API (Week1)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ingest_router, prefix="/ingest", tags=["ingest"])
app.include_router(dashboard_router, prefix="/api/v1", tags=["dashboard"])

@app.get("/")
def root():
    return {"status":"ok"}
