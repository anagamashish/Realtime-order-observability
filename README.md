# ⚡ Real‑Time Order Observability & Auto‑Remediation (GKE)

[![CI/CD](https://github.com/<YOUR_GITHUB_USERNAME>/realtime-order-observability/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/<YOUR_GITHUB_USERNAME>/realtime-order-observability/actions/workflows/ci-cd.yml)
![FastAPI](https://img.shields.io/badge/FastAPI-API-green)
![Kubernetes](https://img.shields.io/badge/Kubernetes-GKE-326ce5)
![Terraform](https://img.shields.io/badge/Terraform-IaC-623CE4)
![Observability](https://img.shields.io/badge/Observability-Prometheus%20%7C%20Grafana-orange)

Production‑style demo of SRE practices for a **real‑time order API**: **SLIs/SLOs**, **Prometheus metrics**, **Grafana dashboards**, **alerting rules**, and a sample **auto‑remediation** Job. Infra uses **Terraform (GKE skeleton)** and CI/CD uses **GitHub Actions**.

> **Resume match**: Monitoring, alerting and observability; SLA/SLO implementation; incident management, RCA; CI/CD; reliability engineering.

---

## 🔎 What this shows
- **Order API** (FastAPI) with `/orders` (POST), `/healthz`, `/metrics` (Prometheus).
- **SLOs**: availability and p95 latency for `POST /orders`.
- **Alerting**: PrometheusRule for high error rate/latency → triggers notification (hook; integrate your channel).
- **Auto‑remediation**: Kubernetes Job that scales replicas and clears a test feature flag when alerts fire (manual trigger here).
- **Infra**: Terraform skeleton for **GKE**.
- **CI/CD**: GitHub Actions builds, pushes, and deploys to cluster.

---

## 🗂️ Structure
```
realtime-order-observability/
├─ services/order-api/            # FastAPI app + Dockerfile
├─ services/alert-webhook/        # FastAPI webhook receiver for Prometheus/Alertmanager
├─ k8s/
│  ├─ base/                       # Namespace, Deployment, Service, HPA, Ingress
│  └─ monitoring/                 # Prometheus, PrometheusRule alerts, Grafana dashboard, auto-remediation Job
├─ infra/gcp-gke/                 # Terraform skeleton for GKE
├─ .github/workflows/ci-cd.yml    # CI/CD pipeline
└─ docs/
   └─ rca-template.md             # RCA/incident doc
```

---

## 🧪 Run locally
```bash
# Order API
docker build -t order-api:local ./services/order-api
docker run -p 8080:8080 order-api:local

curl -s http://localhost:8080/healthz
curl -s -X POST http://localhost:8080/orders -H 'Content-Type: application/json' -d '{"order_id":"o-1","amount":99.5}'
curl -s http://localhost:8080/metrics | head

# Alert Webhook (optional)
docker build -t alert-webhook:local ./services/alert-webhook
docker run -p 9095:9095 alert-webhook:local
curl -s -X POST http://localhost:9095/alerts -H 'Content-Type: application/json' -d '{"alerts":[{"labels":{"alertname":"TestAlert","severity":"page"}}]}'
```

---

## ☸️ Deploy to Kubernetes
```bash
kubectl apply -f k8s/base/namespace.yaml
kubectl apply -f k8s/base/deployment.yaml
kubectl apply -f k8s/base/service.yaml
kubectl apply -f k8s/base/hpa.yaml
kubectl apply -f k8s/base/ingress.yaml
kubectl apply -f k8s/monitoring/prometheus.yaml
kubectl apply -f k8s/monitoring/alerts-prometheusrule.yaml
kubectl apply -f k8s/monitoring/auto-remediation-job.yaml
kubectl apply -f k8s/monitoring/alert-webhook.yaml

kubectl -n orders-obsv port-forward svc/order-api 8080:80
kubectl -n orders-obsv port-forward svc/alert-webhook 9095:9095
```

---

## 🔧 CI/CD
Set repo **Secrets**:
- `REGISTRY` (e.g., `ghcr.io/<YOUR_GITHUB_USERNAME>` or GCR/Artifact Registry path)
- `REGISTRY_USER`, `REGISTRY_PASSWORD`
- `KUBE_CONFIG` (base64 kubeconfig)

---

## 📈 SLIs / SLOs
- **Availability**: 2xx/3xx / total for `POST /orders` → **SLO 99.9%** monthly
- **Latency**: p95 for `POST /orders` → **SLO < 250ms**
- **Error budget**: 0.1% monthly

Grafana dashboard panels:
- Request rate, Error rate, p95 latency

---

## 🛠️ Terraform (GKE skeleton)
See `infra/gcp-gke/` for provider and cluster skeleton (uncomment resources, set vars).

---

## 📄 License
MIT
