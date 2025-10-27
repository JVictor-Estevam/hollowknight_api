from fastapi import FastAPI
from app.routes.location_routes import router as location_router
from app.routes.insect_routes import router as insect_router

app = FastAPI(
    title="Hollow Knight Insects API",
    description="API para catalogar e gerenciar os insetos e suas respectivas localizações do jogo Hollow Knight",
    version="1.0.0"
)

app.include_router(location_router)
app.include_router(insect_router)

@app.get("/")
def root():
    return {"message": "Bem-vindo à API de Hollow Knight"}
