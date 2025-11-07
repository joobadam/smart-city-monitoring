from prometheus_client import Gauge, start_http_server
import random
import time

pm25_gauge = Gauge('city_air_quality_pm25', 'PM2.5 air quality', ['district'])
co2_gauge = Gauge('city_air_quality_co2', 'CO2 air quality', ['district'])

districts = {
    'A': {'pm25': (10, 30), 'co2': (350, 450)},
    'B': {'pm25': (15, 35), 'co2': (360, 470)},
    'C': {'pm25': (60, 90), 'co2': (500, 650)},
    'D': {'pm25': (8, 25), 'co2': (320, 400)}
}

start_http_server(8003)

while True:
    for district, ranges in districts.items():
        pm25_value = random.randint(ranges['pm25'][0], ranges['pm25'][1])
        co2_value = random.randint(ranges['co2'][0], ranges['co2'][1])
        pm25_gauge.labels(district=district).set(pm25_value)
        co2_gauge.labels(district=district).set(co2_value)
    time.sleep(20)

