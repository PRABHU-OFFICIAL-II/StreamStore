# 📦 Kafka Order Processing System

### Event-Driven Architecture using Docker, Python & Apache Kafka (KRaft)

![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge\&logo=docker\&logoColor=white)
![Kafka](https://img.shields.io/badge/Apache_Kafka-231F20?style=for-the-badge\&logo=apachekafka\&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker_Compose-1E4C8F?style=for-the-badge\&logo=docker\&logoColor=white)

---

## 🚀 Overview

This project demonstrates a **real-world event-driven architecture** using:

* Apache Kafka (KRaft mode – No Zookeeper)
* Docker
* Docker Compose
* Python with `confluent-kafka`

The system simulates a **food ordering pipeline** where:

1. A Producer publishes order events.
2. Kafka stores the events in a topic.
3. A Consumer processes and logs the orders.

---

# 🏗️ Architecture Diagram

```mermaid
flowchart LR
    subgraph Application Layer
        A[Python Producer]
        C[Python Consumer]
    end

    subgraph Messaging Layer
        B[Apache Kafka Broker]
        T[(orders Topic)]
    end

    A -->|Publish JSON Event| B
    B --> T
    T -->|Consume Event| C
    C --> D[Order Processed]
```

---

# 📂 Project Structure

```
kafka-order-processing/
│
├── docker-compose.yaml
├── producer.py
├── consumer.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Prerequisites

Before running this project, make sure you have:

### 1️⃣ Docker Installed

Install from: [https://www.docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop)

Verify:

```bash
docker --version
```

### 2️⃣ Docker Compose

```bash
docker compose version
```

### 3️⃣ Python 3.8+

```bash
python --version
```

### 4️⃣ Install Python Dependencies

```
pip install confluent-kafka
```

---

# 🐳 Step 1 – Start Kafka (KRaft Mode)

```bash
docker compose up -d
```

Verify container:

```bash
docker ps
```

---

# 🧵 Step 2 – Create Topic (If Needed)

```bash
docker exec -it kafka kafka-topics \
  --create \
  --topic orders \
  --bootstrap-server localhost:9092 \
  --partitions 1 \
  --replication-factor 1
```

---

# 📨 Step 3 – Run Consumer First

```bash
python consumer.py
```

You should see:

```
🟢 Consumer is running and is subscribed to topic orders
```

---

# 📤 Step 4 – Run Producer

```bash
python producer.py
```

Output:

```
Message delivered ✅ to orders [0]
```

Consumer Output:

```
📦 Received order: 4 x Paneer Bowl from Mansi
```

---

# 🧠 Technical Concepts Demonstrated

* Event-driven architecture
* Message serialization (JSON → bytes)
* Kafka topics & partitions
* Consumer groups
* Offset management
* KRaft mode (Kafka without Zookeeper)
* Containerized infrastructure

---

# 🔍 Useful Debug Commands

### List topics

```bash
docker exec -it kafka kafka-topics --list --bootstrap-server localhost:9092
```

### Consume messages manually

```bash
docker exec -it kafka kafka-console-consumer \
  --bootstrap-server localhost:9092 \
  --topic orders \
  --from-beginning
```

---

# 🛑 Stop & Clean

Stop containers:

```bash
docker compose down
```

Remove volumes:

```bash
docker compose down -v
```

---

# 🏆 Why This Project Is Portfolio-Worthy

* Uses modern Kafka KRaft architecture
* Fully containerized
* Production-like message flow
* Demonstrates backend system design understanding
* Easily extendable to microservices architecture

---

# 🚀 Future Enhancements (In plan to add)

* Add FastAPI REST layer
* Add multi-broker cluster
* Add Schema Registry
* Add Avro/Protobuf serialization
* Add Redis caching
* Add Kubernetes deployment
* Add Monitoring with Prometheus + Grafana

---

# 🎯 If You Want Next Level Upgrade

I am planning to do the following as an enhancement:

* Add FastAPI layer (real API endpoint → Kafka)
* Convert this into Microservices architecture
* Create a Kubernetes version
* Add CI/CD pipeline (GitHub Actions)

Hope it's helpful to understand 😎
