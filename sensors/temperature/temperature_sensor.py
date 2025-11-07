from prometheus_client import Gauge, start_http_server
import random
import time

temp_gauge = Gauge('city_temperature_celsius', 'Temperature in Celsius', ['district', 'sensor_id', 'lat', 'lon'])

districts = {
    'A': {'base_temp': 22, 'lat': '47.5', 'lon': '19.0'},
    'B': {'base_temp': 21, 'lat': '47.6', 'lon': '19.1'},
    'C': {'base_temp': 24, 'lat': '47.4', 'lon': '19.2'},
    'D': {'base_temp': 20, 'lat': '47.3', 'lon': '18.9'}
}

start_http_server(8002)

while True:
    for district, config in districts.items():
        for i in range(1, 6):
            sensor_id = f'{district}-TEMP-{i:03d}'
            temperature = config['base_temp'] + random.uniform(-3, 3)
            temp_gauge.labels(
                district=district,
                sensor_id=sensor_id,
                lat=config['lat'],
                lon=config['lon']
            ).set(temperature)
    time.sleep(15)

