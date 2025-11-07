FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY airquality_sensor.py .

EXPOSE 8003

CMD ["python", "airquality_sensor.py"]

