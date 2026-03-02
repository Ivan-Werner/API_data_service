import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('YANDEX_API_KEY', '')
CITY = os.getenv('CITY', 'Moscow')
LATITUDE = float(os.getenv('LATITUDE', '55.7558'))
LONGITUDE = float(os.getenv('LONGITUDE', '37.6176'))

YANDEX_WEATHER_URL = 'https://api.weather.yandex.ru/v2/forecast'

DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'port': os.getenv('DB_PORT', '5432'),
    'database': os.getenv('DB_NAME', 'weather_db'),
    'user': os.getenv('DB_USER', 'postgres'),
    'password': os.getenv('DB_PASSWORD', 'postgres')
}

INTERVAL_MINUTES = int(os.getenv('INTERVAL', '5'))

LOG_DIR = 'logs'
ERROR_LOG_FILE = 'errors.log'

