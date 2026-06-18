from fastapi import FastAPI
import random

app = FastAPI()

pagamentos_aprovados = 0
pagamentos_recusados = 0

@app.get("/health")
def health():
    return {
        "status": "ok",
        "servico": "pagamento"
    }

@app.post("/processar")
def processar_pagamento(payload: dict):

    global pagamentos_aprovados
    global pagamentos_recusados

    valor_total = payload.get("valor_total", 0)

    if valor_total > 1500:
        pagamentos_recusados += 1

        return {
            "status": "recusado"
        }

    aprovado = random.random() < 0.8

    if aprovado:
        pagamentos_aprovados += 1

        return {
            "status": "aprovado"
        }

    pagamentos_recusados += 1

    return {
        "status": "recusado"
    }

@app.get("/metrics")
def metrics():

    total = pagamentos_aprovados + pagamentos_recusados

    taxa_aprovacao = 0

    if total > 0:
        taxa_aprovacao = round(
            (pagamentos_aprovados / total) * 100,
            2
        )

    return {
        "pagamentos_aprovados": pagamentos_aprovados,
        "pagamentos_recusados": pagamentos_recusados,
        "taxa_aprovacao": taxa_aprovacao
    }
    