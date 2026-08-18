# Resilient Job Ingestion Pipeline & Telemetry Engine

A production-grade, fault-tolerant job ingestion microservice built with **FastAPI**, featuring controlled human-like rate pacing, circuit-breaker auto-tripping, source health diagnostics, and strict data normalization via **Pydantic**.

---

## 🚀 Live Demo & Repository
* **Live Deployment:** [https://acdyon-scraper-1.onrender.com](https://acdyon-scraper-1.onrender.com)
* **GitHub Repository:** [https://github.com/vipasharai/acdyon-scraper](https://github.com/vipasharai/acdyon-scraper)

---

## 🛠️ Architecture & Key Features

* **Anti-Detection Request Pacing:** Uses jitter delays (350–650 ms) and standard browser session headers to avoid uniform scraping patterns.
* **Resilient Plan B Failover:** Implements a circuit-breaker mechanism to gracefully degrade to secondary cached streams during upstream HTTP 429 rate-limiting.
* **Chaos & Self-Healing Lab:** Built-in interactive testbed to simulate HTTP 429 faults, auto-healing recovery, and retry stress handling.
* **Strict Schema Normalization:** Validates all incoming payloads with Pydantic contracts to prevent layout shifts and zero-record silent failures.
* **Telemetry Diagnostics:** Real-time metrics dashboard tracking latency, circuit status, and detection risk vectors.

---

## 📂 Project Structure

```text
acdyon-scraper/
├── templates/
│   └── index.html          # Unified Telemetry & Chaos Dashboard UI
├── DECISIONS.md            # System design specifications & AI audit
├── main.py                 # FastAPI backend & ingestion engine
├── Procfile                # Cloud deployment configuration
├── requirements.txt        # Production dependencies
└── README.md               # Project documentation
