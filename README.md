# Kafka Demo

## About

This project demonstrates how to:
- Run a Kafka cluster for local development with Docker Compose
- Use Kafka REST Proxy to send and receive messages in Avro and JSON format
- Enable schema validation with Schema Registry


## Prerequisites

- Docker
- Docker Compose
- Python 3.12
- Visual Studio Code IDE


## Setup

Install recommended extensions for the workspace:
- Jupytext for Notebooks: Open and execute Python scripts as Jupyter Notebooks
- Better Outline: Easy to navigate to code blocks in the side bar

Set up Python virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate
```


## Running scripts

Start kafka cluster:
```bash
docker compose up
```

Open each script in `scripts/` directory in VS Code and select "Run Cell" or press Shift+Enter to run it.


## Clean up

Stop kafka cluster:
```bash
docker compose down
```


## Project Structure

```
.
├── docker-compose.yml
├── scripts
│   ├── avro.py
│   ├── cleanup.py
│   ├── json.py
│   ├── rest-proxy.py
│   └── schema-registry.py
└── README.md
```

- `docker-compose.yml`: Docker Compose configuration to run Kafka cluster for local development with Kafka REST Proxy and Schema Registry
- `scripts`: contains Python scripts to demonstrate common workflows with Kafka
  - `avro.py`: send and receive messages in Avro format
  - `json.py`: to send and receive messages in JSON format
  - `cleanup.py`: clean up Kafka resources, e.g., consumer, topic
  - `rest-proxy.py`: snippets for Kafka REST Proxy
  - `schema-registry.py`: snippets for Schema Registry


## Docker Compose

The `docker-compose.yml` file defines a complete Kafka ecosystem with three main services:

- **broker-1** (Apache Kafka Broker): Acts as both Kafka broker and controller (KRaft mode)
- **schema-registry** (Confluent Schema Registry): store and manage schemas
- **rest-proxy** (Kafka REST Proxy): 
  - Provides HTTP REST API interface to interact with Kafka
  - Connects to Schema Registry (`schema-registry:8081`) to handle message serdes with schema validation

```
┌─────────────────┐    HTTP/REST     ┌─────────────────┐
│   rest-proxy    │◄─────────────────┤  External Apps  │
│   (port 8082)   │                  │   (port 8082)   │
└─────────┬───────┘                  └─────────────────┘
          │
          │ Kafka Protocol
          ▼
┌─────────────────┐    Kafka Protocol ┌─────────────────┐
│    broker-1     │◄──────────────────┤ schema-registry │
│   (port 9092)   │                   │   (port 8081)   │
└─────────────────┘                   └─────────┬───────┘
          ▲                                     │
          │                                     │
          │ HTTP/REST                           │ HTTP/REST
          │                                     ▼
┌─────────────────────────────────────────────────────────┐
│              External Applications                      │
│         (Python scripts, clients, etc.)                 │
└─────────────────────────────────────────────────────────┘
```
