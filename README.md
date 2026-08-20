# 🚀 High-Availability Production-Ready Task Platform Infrastructure

A highly secure, resilient, and dynamically scalable multi-tier web infrastructure. This repository showcases advanced Docker engineering practices, moving beyond standard setups to implement strict production-grade platform design patterns.

---

## 🏗️ 1. Architecture Topology & Network Segregation

The cluster architecture strictly enforces the **Zero-Trust Network Isolation** principle by decoupling the public-facing proxy from the stateful storage layers using container-level virtual networks.

```text
[ Internet / Public Traffic: Port 80 ]
                  │
                  ▼
       ┌────────────────────┐
       │ Nginx Reverse Proxy│  (Binds to host port 80)
       └──────────┬─────────┘
                  │
    ============= │ ============= [ frontend-net: Isolated Bridge ]
                  ▼
       ┌────────────────────┐
       │  FastAPI Backend   │  (Scalable: app-1, app-2)
       └──────────┬─────────┘
                  │
    ============= │ ============= [ backend-net: Deep Private Bridge ]
                  ├───┬──────────────┐
                  │   │              │
                  ▼   ▼              ▼
       ┌────────────────────┐  ┌────────────────────┐
       │ PostgreSQL Ledger  │  │    Redis Cache     │
       │  (Persistent HDD)  │  │  (Transient RAM)   │
       └────────────────────┘  └────────────────────┘
```

### 🔒 Security & Traffic Isolation Design:
* **`frontend-net`:** Restricts communication solely between the Nginx ingress gateway and the FastAPI application tier.
* **`backend-net`:** A completely dark backend private network. PostgreSQL and Redis have no access to Nginx or the public internet, mitigating lateral movement risks in case of a proxy breach.

---

## 🛠️ 2. Core Platform Engineering Features

### 🛡️ A. Secure Non-Root Execution Context
By default, Docker containers run processes as `root`. To mitigate host-takeover vulnerabilities, this infrastructure crafts a dedicated Linux system group and unprivileged user (`appuser`). The application binaries and runtime execute entirely within an isolated Python Virtual Environment (`/opt/venv`), enforcing tight security perimeters.

### ⏱️ B. Intelligent Proactive Health Checking
Instead of blindly relying on container runtime uptime, this architecture introduces a custom multi-dependency `/healthz` probe in the application tier.
* Docker dynamically verifies PostgreSQL database connectivity and Redis operational pings every 10 seconds.
* Structural application dependencies leverage conditional deployment constraints (`service_healthy`), preventing catastrophic cascade failures during rolling startups.

### 📉 C. Hardened Resource Limits
To protect the host OS from memory leaks or denial-of-service (DoS) bursts, hard hardware thresholds are declaratively applied:
* **Application / Database Nodes:** Capped at `512M` RAM and `0.50` CPU shares.
* **Nginx / Caching Proxies:** Capped at `256M` RAM and `0.25` CPU shares.

### ⚖️ D. Dynamic Scaling & Load Balancing
The proxy topology abstracts backend references to a single upstream upstream service locator (`backend:8000`). Utilizing the embedded Docker Engine DNS, traffic is load balanced seamlessly via **Round-Robin** across an arbitrary number of background container replicas without requiring configuration hardcoding.

---

## 📁 3. System Directory Blueprint

```text
containerized-task-platform/
├── .env                # Encrypted infrastructure database credentials (Git ignored)
├── compose.yaml        # Main multi-container declarative topology & scheduler orchestration
├── README.md           # Professional deployment and architectural specification documentation
├── backend/
│   ├── main.py         # Asynchronous FastAPI logic with programmatic internal dependency monitoring
│   ├── requirements.txt# Manifest locking production Python application dependencies
│   └── Dockerfile      # Optimized multi-stage production builder recipe
└── nginx/
    └── nginx.conf      # Reverse proxy layer with explicit X-Forwarded tracing headers
```

---

## ⚡ 4. Rapid Production Deployment

### Prerequisite Environment Configuration (`.env`):
Create a root `.env` file containing the runtime parameter abstractions:
```env
POSTGRES_DB=app_db
POSTGRES_USER=app_user
POSTGRES_PASSWORD=SuperSecretPassword123!
DB_NAME=app_db
DB_USER=app_user
DB_PASSWORD=SuperSecretPassword123!
```

### Spin up the core cluster:
```bash
docker compose up -d --build
```

### Dynamically scale the application tier horizontally with load balancing:
```bash
docker compose up -d --scale backend=2
```

### Inspect the real-time cluster orchestrator status and health verification:
```bash
docker compose ps
```
```text
NAME                                     STATUS                        PORTS
containerized-task-platform-backend-1    Up About a minute (healthy)   8000/tcp
containerized-task-platform-backend-2    Up 20 seconds (healthy)       8000/tcp
containerized-task-platform-nginx-1      Up About a minute             0.0.0.0:80->80/tcp
containerized-task-platform-postgres-1   Up 2 minutes (healthy)        5432/tcp
containerized-task-platform-redis-1      Up 2 minutes (healthy)        6379/tcp
```

