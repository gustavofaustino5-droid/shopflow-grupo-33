from fastapi import FastAPI
from database import criar_tabelas
import sqlite3
import uuid
from datetime import datetime
import requests

app = FastAPI()


@app.on_event("startup")
def startup():
    criar_tabelas()


@app.get("/health")
def health():
    return {
        "status": "ok",
        "servico": "pedido"
    }


@app.post("/pedidos")
def criar_pedido(payload: dict):

    pedido_id = str(uuid.uuid4())
    correlation_id = str(uuid.uuid4())
    valor_total = payload.get("valor_total", 100)

    conn = sqlite3.connect("pedido.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO pedidos (
            pedido_id,
            correlation_id,
            status,
            pagamento_ok,
            fraude_ok,
            criado_em
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        pedido_id,
        correlation_id,
        "criado",
        None,
        None,
        datetime.now().isoformat()
    ))

    conn.commit()

    try:
        resposta = requests.post(
            "http://127.0.0.1:8002/processar",
            json={
                "valor_total": valor_total
            },
            timeout=5
        )

        resultado = resposta.json()

    except Exception:
        resultado = {
            "status": "recusado"
        }

    if resultado["status"] == "aprovado":

        try:
            requests.post(
                "http://127.0.0.1:8003/despachar",
                json={
                    "pedido_id": pedido_id
                },
                timeout=10
            )
        except Exception:
            pass

        cursor.execute("""
            UPDATE pedidos
            SET status = ?, pagamento_ok = ?
            WHERE pedido_id = ?
        """, (
            "confirmado",
            True,
            pedido_id
        ))

        status_final = "confirmado"

    else:

        cursor.execute("""
            UPDATE pedidos
            SET status = ?, pagamento_ok = ?
            WHERE pedido_id = ?
        """, (
            "cancelado",
            False,
            pedido_id
        ))

        status_final = "cancelado"

    conn.commit()
    conn.close()

    return {
        "pedido_id": pedido_id,
        "correlation_id": correlation_id,
        "status": status_final
    }


@app.get("/pedidos/{pedido_id}")
def consultar_pedido(pedido_id: str):

    conn = sqlite3.connect("pedido.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            pedido_id,
            correlation_id,
            status,
            pagamento_ok,
            fraude_ok,
            criado_em
        FROM pedidos
        WHERE pedido_id = ?
    """, (pedido_id,))

    pedido = cursor.fetchone()

    conn.close()

    if not pedido:
        return {
            "erro": "Pedido nao encontrado"
        }

    return {
        "pedido_id": pedido[0],
        "correlation_id": pedido[1],
        "status": pedido[2],
        "pagamento_ok": pedido[3],
        "fraude_ok": pedido[4],
        "criado_em": pedido[5]
    }


@app.get("/metrics")
def metrics():

    conn = sqlite3.connect("pedido.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM pedidos")
    total_criados = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM pedidos WHERE status='confirmado'")
    total_confirmados = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM pedidos WHERE status='cancelado'")
    total_cancelados = cursor.fetchone()[0]

    cursor.execute("""
        SELECT pedido_id, status, criado_em
        FROM pedidos
        ORDER BY criado_em DESC
        LIMIT 50
    """)

    pedidos_recentes = []

    for row in cursor.fetchall():
        pedidos_recentes.append({
            "pedido_id": row[0],
            "status": row[1],
            "criado_em": row[2]
        })

    conn.close()

    return {
        "total_criados": total_criados,
        "total_confirmados": total_confirmados,
        "total_cancelados": total_cancelados,
        "total_entregues": 0,
        "pedidos_recentes": pedidos_recentes
    }
    