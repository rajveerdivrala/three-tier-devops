# 3-Tier DevOps Hands-On Lab

An end-to-end 3-tier web application (**Frontend + FastAPI Backend + PostgreSQL**) built to practice modern DevOps workflows across 8 phases:
- **Source & CI/CD:** Git/GitHub + Jenkins (Webhook CI/CD)
- **Containers & Security:** Docker, Trivy image scanning, Docker Hub
- **Orchestration & Operations:** Kubernetes (Rolling Updates & Rollback)
- **Observability:** Prometheus & Grafana

## Project Structure

```text
three-tier-devops/
├── frontend/     # Web UI
├── backend/      # FastAPI application & dependencies
├── database/     # SQL initialization scripts
├── k8s/          # Kubernetes manifests (upcoming)
└── monitoring/   # Prometheus & Grafana configs (upcoming)
