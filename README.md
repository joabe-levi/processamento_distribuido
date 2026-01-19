# 📊 Sistema de Processamento Distribuído de Dados Bancários  
**Arquitetura Baseada em Eventos com Kafka, Django e Flask**

![Arquitetura do Sistema](./docs/architecture.jpg)

---

## 🧠 Visão Geral

Este projeto implementa um **sistema de processamento distribuído e assíncrono de dados bancários**, utilizando uma **arquitetura orientada a eventos**.  
O objetivo é permitir **importação, processamento em larga escala, monitoramento em tempo real e geração de insights inteligentes**, de forma **escalável, desacoplada e resiliente**.

Toda a solução é **containerizada com Docker**, permitindo fácil execução, escalabilidade horizontal e isolamento de responsabilidades.

---

## 🏗️ Arquitetura Geral

A arquitetura é baseada nos seguintes princípios:

- Event-Driven Architecture (EDA)
- Processamento Assíncrono
- Escalabilidade Horizontal via Kafka Consumers
- Separação Clara de Responsabilidades
- Django como Orquestrador
- Kafka como Backbone de Comunicação
- Redis para Estado e Progresso
- PostgreSQL como Fonte de Verdade

A imagem acima ilustra o fluxo completo do sistema.

---

## 🧱 Componentes do Sistema (Docker Containers)

### 🌐 Browser (Usuário)
- Acessa o Dashboard Web
- Inicia importações
- Acompanha status em tempo real
- Solicita geração de insights com IA

### 🟢 Django Backend (`django`)
- Porta: 8000  
- Interface Web (Dashboard)
- API REST
- Orquestração do sistema
- Persistência final dos dados
- Serviço de IA / LLM

### 🔵 Flask Import Service (`flask`)
- Porta: 5000  
- Inicia importações
- Endpoints:
  - /imports/start
  - /imports/{id}/status
  - /imports/health

### 🟠 Apache Kafka (`kafka`)
- Backbone do sistema
- Tópicos:
  - import.commands
  - import.data

### ⚙️ Consumers Kafka
- command-consumer: inicia processamento
- data-consumer: processa CSV em streaming

### 🔴 Redis
- Status das importações
- Progresso (%)
- Contadores

### 🟣 PostgreSQL
- Dados bancários processados
- Histórico
- Insights gerados pela IA

### 🤖 Serviço de IA / LLM
- Geração de insights executivos
- Endpoints:
  - /llm/generate_insight
  - /llm/latest_insight

---

## 🔄 Fluxo de Funcionamento

1. Usuário inicia importação no Dashboard  
2. Django orquestra a requisição  
3. Flask publica comando no Kafka  
4. Consumers processam os dados  
5. Redis atualiza o status  
6. PostgreSQL persiste os dados  
7. IA analisa e gera insights  

---

## 🚀 Como Executar

```bash
docker compose up -d --build
```

Acesse:
- Dashboard: http://localhost:8000

---

## 🎓 Contexto

Projeto desenvolvido com foco em **Engenharia de Dados**, **Arquitetura de Software** e **Processamento Distribuído**, alinhado a cenários reais de mercado.
