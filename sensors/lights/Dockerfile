FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY lights_sensor.py .

EXPOSE 8004

CMD ["python", "lights_sensor.py"]

