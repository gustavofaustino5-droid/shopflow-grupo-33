ShopFlow - Microsserviços e Arquitetura Orientada a Eventos
Grupo 33

Projeto acadêmico desenvolvido utilizando microsserviços, comunicação orientada a eventos e dashboard de monitoramento.

Tecnologias Utilizadas
Python 3.11
FastAPI
SQLite
Streamlit
RabbitMQ
Docker
Docker Compose
Estrutura do Projeto
Serviço de Pedido
Serviço de Pagamento
Serviço de Logística
Dashboard
RabbitMQ
Como Executar
Utilizando Docker

docker-compose up

Execução Local
Pedido

py -m uvicorn main --reload --port 8001

Pagamento

py -m uvicorn main --reload --port 8002

Logística

py -m uvicorn main --reload --port 8003

Dashboard

py -m streamlit run app.py

Endpoints
Pedido
GET /health
POST /pedidos
GET /pedidos/{id}
GET /metrics
Pagamento
GET /health
POST /processar
GET /metrics
Logística
GET /health
POST /despachar
GET /metrics
Dashboard

O dashboard possui três abas:

Saúde dos Serviços
Comunicação ao Vivo
KPIs
Funcionalidades
Criação de pedidos
Aprovação e recusa de pagamentos
Despacho logístico
Consulta de métricas
Dashboard em tempo real
Tags de Entrega
modulo-2
modulo-3
modulo-4
modulo-5
