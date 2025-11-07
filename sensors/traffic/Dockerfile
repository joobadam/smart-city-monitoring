FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY traffic_sensor.py .

EXPOSE 8001

CMD ["python", "traffic_sensor.py"]

