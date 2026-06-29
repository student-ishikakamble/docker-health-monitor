# 🚀 Docker Container Health Monitor

A lightweight DevOps monitoring tool built with Python and Docker SDK to track the health and resource utilization of Docker containers in real time.

## 📌 Overview

Docker Container Health Monitor provides visibility into running containers by displaying:

* Container status
* CPU utilization
* Memory consumption
* Infrastructure summary
* Container health insights

This project demonstrates practical DevOps skills including container monitoring, automation, and infrastructure observability.

---

## 🏗️ Architecture

```text
+---------------------+
| Docker Containers   |
+----------+----------+
           |
           v
+---------------------+
| Docker SDK (Python) |
+----------+----------+
           |
           v
+---------------------+
| Health Monitor Tool |
+----------+----------+
           |
           v
+---------------------+
| CLI Dashboard       |
+---------------------+
```

---

## ✨ Features

* Real-time Docker container monitoring
* CPU usage tracking
* Memory usage tracking
* Running and stopped container detection
* Infrastructure summary dashboard
* Lightweight and easy to deploy

---

## 🛠️ Tech Stack

| Technology | Purpose                |
| ---------- | ---------------------- |
| Python     | Core application       |
| Docker SDK | Docker API integration |
| Tabulate   | Dashboard formatting   |
| Docker     | Container platform     |

---

## 📂 Project Structure

```text
docker-health-monitor/
│
├── monitor.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/student-ishikakamble/docker-health-monitor.git
cd docker-health-monitor
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Ensure Docker Desktop is running.

Run:

```bash
python monitor.py
```

---

## 📊 Sample Output

```text
🚀 DOCKER HEALTH MONITOR

Container    Status    CPU      Memory
----------------------------------------
fastapi      running   0.03%    47.68 MB
nginx        running   0.00%    5.78 MB
postgres     running   0.00%    37.33 MB
redis        running   0.02%    14.50 MB

📊 SUMMARY
Running containers: 4
Stopped containers: 0
```

---

## 🎯 Key Learnings

* Docker container management
* Python automation
* Resource monitoring
* DevOps observability concepts
* CLI dashboard development

---

## 🚀 Future Enhancements

* FastAPI web dashboard
* Grafana integration
* Prometheus metrics export
* Kubernetes monitoring support
* Email and Slack alerts
* Health score calculation

---

## 👩‍💻 Author

Ishika Kamble

Aspiring DevOps & Cloud Engineer

GitHub: https://github.com/student-ishikakamble
