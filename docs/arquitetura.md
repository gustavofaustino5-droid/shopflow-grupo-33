# Arquitetura ShopFlow

## Visão Geral

O ShopFlow é um marketplace baseado em microsserviços orientados a eventos.

Os serviços se comunicam através do RabbitMQ, sem chamadas diretas entre eles.

## Serviços

### Pedido
Responsável pela criação e gerenciamento dos pedidos.

### Pagamento
Responsável pelo processamento dos pagamentos.

### Logística
Responsável pelo envio e entrega dos pedidos.

### Antifraude (Mock)
Simula validações antifraude.

### Catálogo (Mock)
Simula atualização de estoque.

## Broker de Mensagens

Broker escolhido: RabbitMQ

Motivos:
- Fácil configuração
- Boa documentação
- Adequado para projetos acadêmicos
- Integração simples com Python

## Bancos de Dados

- Pedido → PostgreSQL
- Pagamento → PostgreSQL
- Logística → PostgreSQL

## Dashboard

Dashboard desenvolvido utilizando Streamlit para monitoramento dos eventos e dos microsserviços.

## Fluxo de Eventos

pedido.criado
↓
pedido.aprovado_fraude
↓
pedido.confirmado
↓
estoque.atualizado
↓
pagamento.aprovado
↓
pedido.enviado
↓
pedido.entregue