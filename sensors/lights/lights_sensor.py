from prometheus_client import Gauge, start_http_server
import random
import time

lights_on_gauge = Gauge('city_lights_on', 'Number of lights on', ['district'])
brightness_gauge = Gauge('city_lights_brightness_percent', 'Brightness percentage', ['district'])

districts = ['A', 'B', 'C', 'D']

start_http_server(8004)

while True:
    current_hour = time.localtime().tm_hour
    
    if 6 <= current_hour < 20:
        lights_on_range = (0, 10)
        brightness_range = (0, 30)
    else:
        lights_on_range = (80, 100)
        brightness_range = (70, 100)
    
    for district in districts:
        lights_on = random.randint(lights_on_range[0], lights_on_range[1])
        brightness = random.randint(brightness_range[0], brightness_range[1])
        lights_on_gauge.labels(district=district).set(lights_on)
        brightness_gauge.labels(district=district).set(brightness)
    
    time.sleep(30)

