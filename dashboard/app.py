import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="ShopFlow Dashboard",
    layout="wide"
)

st.title("🚚 ShopFlow Dashboard")

aba1, aba2, aba3 = st.tabs([
    "Saúde dos Serviços",
    "Comunicação ao Vivo",
    "KPIs"
])

# Busca métricas do serviço Pedido
try:
    pedido = requests.get(
        "http://127.0.0.1:8001/metrics",
        timeout=2
    ).json()

    pedido_online = True

except:
    pedido_online = False
    pedido = None

# ABA 1
with aba1:

    st.header("Saúde dos Serviços")

    col1, col2, col3 = st.columns(3)

    with col1:
        if pedido_online:
            st.success("🟢 Pedido ONLINE")
        else:
            st.error("🔴 Pedido OFFLINE")

    with col2:
        st.warning("🟡 Pagamento (não implementado)")

    with col3:
        st.warning("🟡 Logística (não implementado)")

# ABA 2
with aba2:

    st.header("Comunicação ao Vivo")

    if pedido_online:

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Pedidos Criados",
                pedido["total_criados"]
            )

        with col2:
            st.metric(
                "Confirmados",
                pedido["total_confirmados"]
            )

        with col3:
            st.metric(
                "Cancelados",
                pedido["total_cancelados"]
            )

        st.subheader("Últimos Pedidos")

        df = pd.DataFrame(
            pedido["pedidos_recentes"]
        )

        st.dataframe(
            df,
            use_container_width=True
        )

# ABA 3
with aba3:

    st.header("KPIs")

    if pedido_online:

        criados = pedido["total_criados"]
        confirmados = pedido["total_confirmados"]

        taxa_conversao = 0

        if criados > 0:
            taxa_conversao = round(
                (confirmados / criados) * 100,
                2
            )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Taxa de Conversão",
                f"{taxa_conversao}%"
            )

        with col2:
            st.metric(
                "Pedidos Entregues",
                pedido["total_entregues"]
            )
            