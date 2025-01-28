from fastapi import FastAPI
from app.routes.weather import router as weather_router

app = FastAPI(title='Weather API', version='1.0.0')

app.include_router(weather_router)