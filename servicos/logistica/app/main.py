from fastapi import FastAPI
import time

app = FastAPI()

pedidos_despachados = 0
pedidos_entregues = 0


@app.get("/health")
def health():
    return {
        "status": "ok",
        "servico": "logistica"
    }


@app.post("/despachar")
def despachar(payload: dict):
    global pedidos_despachados
    global pedidos_entregues

    pedido_id = payload.get("pedido_id")

    pedidos_despachados += 1

    time.sleep(2)

    pedidos_entregues += 1

    return {
        "pedido_id": pedido_id,
        "status": "entregue"
    }


@app.get("/metrics")
def metrics():
    return {
        "despachados": pedidos_despachados,
        "entregues": pedidos_entregues,
        "sla_cumprido": pedidos_entregues
    }
    