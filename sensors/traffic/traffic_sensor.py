from prometheus_client import Gauge, start_http_server
import random
import time

traffic_gauge = Gauge('city_traffic_vehicles', 'Number of vehicles', ['location', 'sensor_id'])

locations = ['Main_Street', 'Park_Avenue', 'Fifth_Avenue', 'Downtown', 'Highway_Exit']

start_http_server(8001)

sensor_id = 1

while True:
    for location in locations:
        vehicle_count = random.randint(30, 250)
        traffic_gauge.labels(location=location, sensor_id=f'sensor_{sensor_id}').set(vehicle_count)
    time.sleep(10)

