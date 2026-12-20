import os

MEROSS_EMAIL = os.environ.get('MEROSS_EMAIL')
MEROSS_PASSWORD = os.environ.get('MEROSS_PASSWORD')


MEROSS_PLUG_NAME = "christmas"

MEROSS_API_URL = "https://iotx-eu.meross.com"# config.py

TARGET_TEMPERATURE = 17.5

HYSTERESIS = 0.5

READ_INTERVAL = 30