from fastapi import APIRouter, HTTPException, Query
from app.services.weather_service import fetch_weather_data
from app.services.deploy_service import save_weather_data
from app.services.db_service import log_event

router = APIRouter()

@router.get("/weather")
async def get_weather_data(city: str = Query(..., description="City to fetch weather data for")):
  try:
    data, cache_hit = await fetch_weather_data(city)
    if not cache_hit:
      file_path = save_weather_data(city, data)
      log_event(city, file_path)
    return data
  except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))