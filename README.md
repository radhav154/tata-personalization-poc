# Tata Personalization PoC

This repository contains a lightweight proof-of-concept for converting anonymous website visitors into leads via real-time behavioral tracking, simple ML-based scoring and a rules engine that triggers personalized CTAs.

## Structure
- frontend/: Tracking JS + demo HTML
- backend/: FastAPI backend + simple SQLite ingestion + personalization + rules engine
- infra/: DB schema

## Quickstart (local)
1. Start backend:
   - Python venv, then:
     ```bash
     pip install -r backend/requirements.txt
     uvicorn backend.app.main:app --reload --port 8000
     ```
2. Serve frontend:
   ```bash
   cd frontend
   python -m http.server 8080
   ```
3. Open http://localhost:8080 in browser, accept consent and interact.

## Files of interest
- frontend/tracking.js
- backend/app/main.py
- backend/app/personalization.py
- backend/app/rules_engine.py
- backend/app/events.py
- backend/app/crm.py

## Notes
- This is a PoC. For production, use Kafka/Kinesis for ingestion, hardened auth, GDPR/DPDPA consent handling, and a scalable analytics store.
