# 🏙️ Smart City Monitoring

> Real-time smart city sensor monitoring with Prometheus and Grafana

[![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)](https://www.python.org/)
[![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=Prometheus&logoColor=white)](https://prometheus.io/)
[![Grafana](https://img.shields.io/badge/grafana-%23F46800.svg?style=for-the-badge&logo=grafana&logoColor=white)](https://grafana.com/)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

---

## 📋 Table of Contents

- [About The Project](#-about-the-project)
  - [Tech Stack](#-tech-stack)
  - [Architecture](#-architecture)
- [Getting Started](#-getting-started)
  - [Quick Start](#-quick-start)
  - [Access Services](#-access-services)
  - [Stop Services](#-stop-services)
- [Dashboard](#-dashboard)
  - [Panels](#-panels)
- [License](#-license)

---

## 🎯 About The Project

Real-time smart city sensor monitoring system that collects, stores, and visualizes data from multiple sensor types using Prometheus for metrics collection and Grafana for visualization.

**Key Features:**
- ✅ Real-time sensor data collection
- ✅ Multiple sensor types (traffic, temperature, air quality, smart lights)
- ✅ Prometheus metrics scraping
- ✅ Grafana dashboards for visualization
- ✅ Docker Compose orchestration

### 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| 🐍 **Language** | Python 3.11 |
| 📊 **Metrics** | Prometheus |
| 📈 **Visualization** | Grafana |
| 🐳 **Containerization** | Docker, Docker Compose |

### 🏗️ Architecture

**4 sensor types generating real-time data:**

| Sensor Type | Configuration | Metrics |
|------------|---------------|---------|
| 🚦 **Traffic Sensors** | 5 locations | Vehicle count per location |
| 🌡️ **Temperature Sensors** | 4 districts, 5 sensors each | Temperature readings |
| 🌬️ **Air Quality Sensors** | 4 districts | PM2.5 and CO2 levels |
| 💡 **Smart Lights Sensors** | 4 districts | Active street lights count |

---

## 🚀 Getting Started

### 🚀 Quick Start

**Start all services:**

```bash
docker-compose up --build
```

### 🌐 Access Services

| Service | URL | Credentials |
|---------|-----|-------------|
| 📊 **Grafana** | http://localhost:3000 | admin/admin |
| 📈 **Prometheus** | http://localhost:9090 | - |
| 🚦 **Traffic Sensor Metrics** | http://localhost:8001/metrics | - |
| 🌡️ **Temperature Sensor Metrics** | http://localhost:8002/metrics | - |
| 🌬️ **Air Quality Sensor Metrics** | http://localhost:8003/metrics | - |
| 💡 **Lights Sensor Metrics** | http://localhost:8004/metrics | - |

### 🛑 Stop Services

```bash
docker-compose down
```

---

## 📊 Dashboard

The Grafana dashboard displays real-time monitoring data from all sensors.

### 📈 Panels

#### 1. 🚦 Traffic - Active Vehicles

- **Type**: Line chart showing vehicle count across 5 locations
- **Locations**: Main_Street, Park_Avenue, Fifth_Avenue, Downtown, Highway_Exit
- **Update Frequency**: Every 10 seconds

#### 2. 🌬️ Average Air Quality (PM2.5)

- **Type**: Gauge display showing average PM2.5 levels
- **Color-coded Thresholds**:
  - 🟢 Green: 0-50
  - 🟡 Yellow: 50-70
  - 🔴 Red: 70+
- **Update Frequency**: Every 20 seconds

#### 3. 🌡️ Temperature Heatmap

- **Type**: Heatmap visualization of 20 temperature sensors
- **Configuration**: 4 districts (A, B, C, D) with 5 sensors each
- **Color Scale**: 17°C (orange) to 27°C (dark orange)
- **Update Frequency**: Every 15 seconds

#### 4. 💡 Smart Lights Active

- **Type**: Stat panel showing number of active street lights
- **Daytime** (6:00-20:00): 0-10 lights active
- **Nighttime**: 80-100 lights active
- **Update Frequency**: Every 30 seconds

---

## 📄 License

Distributed under the MIT License. See `LICENSE` file for more information.

---

<p align="right">(<a href="#️-smart-city-monitoring">back to top</a>)</p>
