# Smart Notification & Alert Hub

An AI-powered event-driven notification platform built with FastAPI, PostgreSQL, worker architecture, and Ollama AI.

This system monitors incoming events, intelligently filters important alerts, prioritizes notifications, applies retry logic, prevents alert fatigue, and delivers alerts across multiple channels.

---

# Features

- Event-driven architecture
- Webhook ingestion
- AI-powered event filtering (Ollama)
- Priority scoring
- Multi-channel notifications
- Email + Slack support
- Retry orchestration with exponential backoff
- Deduplication and cooldown suppression
- Quiet hours and notification scheduling
- Delivery tracking
- Metrics and analytics API
- Worker-based asynchronous processing
- PostgreSQL persistence
- Production-ready backend structure

---

# System Architecture

```text
Webhook/API
    ↓
Event Ingestion
    ↓
PostgreSQL Event Store
    ↓
Event Worker
    ↓
AI Filtering + Rule Engine
    ↓
Notification Creation
    ↓
Notification Worker
    ↓
Delivery Channels
    ├── Email
    └── Slack
```

---

# Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Ollama
- Python
- Docker
- APScheduler

---

# Folder Structure

```text
app/
├── api/
├── ai/
├── channels/
├── core/
├── db/
│   ├── models/
│   └── repositories/
├── schemas/
├── services/
├── utils/
└── workers/
```

---

# Key Backend Concepts Learned

- Event-driven architecture
- Worker orchestration
- Retry systems
- Exponential backoff
- Idempotency
- Deduplication
- Alert fatigue prevention
- AI-assisted backend workflows
- Service layer architecture
- Repository pattern
- Distributed systems thinking

---

# Running The Project

## Start FastAPI

```bash
uvicorn app.main:app --reload
```

## Start Event Worker

```bash
python -m app.workers.event_worker
```

## Start Notification Worker

```bash
python -m app.workers.notification_worker
```

---

# API Endpoints

## Webhook Ingestion

```text
POST /webhooks/event
```

## Metrics Dashboard

```text
GET /metrics/summary
```

## Health Checks

```text
GET /health
GET /health/ready
```

---

# Example Event Payload

```json
{
  "source": "github",
  "event_type": "deployment_failed",
  "severity": "critical",
  "payload": {
    "repository": "backend-api"
  }
}
```

---

# Future Improvements

- RabbitMQ integration
- Redis distributed rate limiting
- SMS notifications
- Push notifications
- React monitoring dashboard
- Real-time WebSocket updates
- Advanced rule engine
- Kubernetes deployment

---

# Why I Built This

I built this project to deeply understand how modern event-driven backend systems work in production environments.

The goal was not just to build a notification system, but to learn:
- asynchronous processing
- system design
- retries and resilience
- alert orchestration
- scalable backend architecture
- AI-assisted workflows

---