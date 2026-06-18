import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="ShopFlow Dashboard",
    layout="wide"
)

st.title("ShopFlow Dashboard")

aba1, aba2, aba3 = st.tabs([
    "Saúde dos Serviços",
    "Comunicação ao Vivo",
    "KPIs"
])

with aba1:

    st.header("Saúde dos Serviços")

    try:
        pedido_health = requests.get("http://127.0.0.1:8001/health").json()
        st.success(f"🟢 Pedido: {pedido_health['status']}")
    except:
        st.error("🔴 Pedido OFFLINE")

    try:
        pagamento_health = requests.get("http://127.0.0.1:8002/health").json()
        st.success(f"🟢 Pagamento: {pagamento_health['status']}")
    except:
        st.error("🔴 Pagamento OFFLINE")

    try:
        logistica_health = requests.get("http://127.0.0.1:8003/health").json()
        st.success(f"🟢 Logística: {logistica_health['status']}")
    except:
        st.error("🔴 Logística OFFLINE")


with aba2:

    st.header("Comunicação ao Vivo")

    try:
        dados = requests.get("http://127.0.0.1:8001/metrics").json()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Pedidos Criados", dados["total_criados"])
        col2.metric("Pedidos Confirmados", dados["total_confirmados"])
        col3.metric("Pedidos Cancelados", dados["total_cancelados"])
        col4.metric("Pedidos Entregues", dados["total_entregues"])

        st.subheader("Gráfico por Status")

        grafico = pd.DataFrame({
            "Status": ["Criados", "Confirmados", "Cancelados", "Entregues"],
            "Quantidade": [
                dados["total_criados"],
                dados["total_confirmados"],
                dados["total_cancelados"],
                dados["total_entregues"]
            ]
        })

        st.bar_chart(grafico.set_index("Status"))

        st.subheader("Pedidos Recentes")

        tabela = pd.DataFrame(dados["pedidos_recentes"])

        st.dataframe(
            tabela,
            use_container_width=True
        )

    except Exception as erro:
        st.error(str(erro))


with aba3:

    st.header("KPIs")

    try:
        pedido = requests.get("http://127.0.0.1:8001/metrics").json()
        pagamento = requests.get("http://127.0.0.1:8002/metrics").json()
        logistica = requests.get("http://127.0.0.1:8003/metrics").json()

        criados = pedido["total_criados"]
        confirmados = pedido["total_confirmados"]
        cancelados = pedido["total_cancelados"]

        taxa_conversao = 0
        taxa_cancelamento = 0
        taxa_entrega = 0

        if criados > 0:
            taxa_conversao = round((confirmados / criados) * 100, 2)
            taxa_cancelamento = round((cancelados / criados) * 100, 2)

        if logistica["despachados"] > 0:
            taxa_entrega = round(
                (logistica["entregues"] / logistica["despachados"]) * 100,
                2
            )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Taxa de Conversão", f"{taxa_conversao}%")
        col2.metric("Taxa Aprovação Pagamentos", f"{pagamento['taxa_aprovacao']}%")
        col3.metric("Taxa de Cancelamento", f"{taxa_cancelamento}%")
        col4.metric("Entregas Concluídas", f"{taxa_entrega}%")

        st.subheader("Resumo de KPIs")

        resumo = pd.DataFrame({
            "Indicador": [
                "Pedidos Criados",
                "Pedidos Confirmados",
                "Pedidos Cancelados",
                "Pagamentos Aprovados",
                "Pagamentos Recusados",
                "Pedidos Despachados",
                "Pedidos Entregues"
            ],
            "Valor": [
                pedido["total_criados"],
                pedido["total_confirmados"],
                pedido["total_cancelados"],
                pagamento["pagamentos_aprovados"],
                pagamento["pagamentos_recusados"],
                logistica["despachados"],
                logistica["entregues"]
            ]
        })

        st.dataframe(
            resumo,
            use_container_width=True
        )

    except Exception as erro:
        st.error(str(erro))
        