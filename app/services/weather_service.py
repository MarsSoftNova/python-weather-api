import aiohttp
import time
from app.cache import cache
from app.config import Config

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

async def fetch_weather_data(city: str):
  if city in cache and time.time() - cache[city]['timestamp'] < 300:
    return cache[city]['data'], True
  
  async with aiohttp.ClientSession() as session:
    async with session.get(BASE_URL, params={"q":city, "appid":Config.API_KEY}) as response:
      if response.status != 200:
        raise ValueError("City not found")
      
      data = await response.json()
      # print(response.status, data["main"])
      cache[city] = {
        "data": data,
        "timestamp": time.time()
      }
      return data, False