
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from starlette.requests import Request
from starlette.responses import Response
import time, random

app = FastAPI(title="Order API", version="1.0.0")

REQS = Counter("http_requests_total", "HTTP requests", ["method", "endpoint", "status"])
LAT = Histogram("request_latency_ms", "Latency (ms)", buckets=(10,25,50,100,200,300,500,1000))

class OrderIn(BaseModel):
    order_id: str = Field(...)
    amount: float = Field(..., ge=0)

def record(method, endpoint, status, t0):
    REQS.labels(method=method, endpoint=endpoint, status=str(status)).inc()
    LAT.observe(max(0, (time.time()*1000 - t0)))

@app.middleware("http")
async def metrics(request: Request, call_next):
    t0 = time.time()*1000
    try:
        resp = await call_next(request)
        status = resp.status_code
    except Exception:
        status = 500
        record(request.method, request.url.path, status, t0)
        raise
    record(request.method, request.url.path, status, t0)
    return resp

@app.get("/healthz")
def healthz():
    return {"status": "ok"}

@app.post("/orders")
def create_order(payload: OrderIn):
    # Fake occasional failure / latency to make metrics interesting
    if random.random() < 0.05:
        raise HTTPException(status_code=503, detail="Downstream unavailable")
    time.sleep(random.uniform(0.005, 0.08))
    return {"order_id": payload.order_id, "status": "created", "amount": payload.amount}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
