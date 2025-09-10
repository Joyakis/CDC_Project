# CDC Project

This project implements a **Change Data Capture (CDC)** pipeline using Debezium, Kafka, PostgreSQL, and Cassandra.  
The pipeline continuously captures database changes (inserts, updates, deletes) from PostgreSQL, streams them via Kafka, and sinks them into Cassandra for analytics or downstream processing then provides monitoring & visualization via Grafana.

---

## 🚀 Features
- Tracks changes in PostgreSQL tables in real time.  
- Uses **Debezium** for CDC (Change Data Capture).  
- Streams changes through **Kafka topics**.  
- Persists changes into **Cassandra** using the Kafka Cassandra Sink Connector.
- Provides real-time monitoring and dashboards via Grafana.
- Includes environment variables stored securely in `.env` (ignored in Git).  

---

## 🛠️ Tech Stack
- **Ubuntu** – development environment  
- **PostgreSQL** – source database  
- **Debezium** – CDC engine to capture DB changes  
- **Kafka** – streaming platform to publish database events  
- **Cassandra** – sink database for storing CDC events
- **Grafana** – visualization and monitoring


---

## ⚙️ Setup

1. **Clone the repo**:
   ```bash
   git clone git@github.com:Joyakis/CDC_Project.git
   cd CDC_Project
   ```

2. **Set environment variables** in a `.env` file:
   ```bash
  DB_NAME=yourdbname
  DB_USER=username
  DB_PASSWORD=password
  DB_HOST=yourhost
  DB_PORT=port
   
   ```

   > ⚠️ The `.env` file is **not committed** for security reasons.

3. **Start services** (example with Docker Compose):
   ```bash
   docker-compose up -d
   ```

4. **Verify CDC**  
   - Insert/update/delete data in PostgreSQL.  
   - Consume events from Kafka topic:
     ```bash
     docker exec -it kafka kafka-console-consumer        --bootstrap-server localhost:9092        --topic dbserver1.public.your_table        --from-beginning
     ```
   - Check that data lands in Cassandra:
     ```bash
     cqlsh -e "SELECT * FROM cdc_keyspace.your_table LIMIT 10;"
     ```

---

## 📊 Example Use Cases
- Real-time analytics dashboards  
- Replicating data from PostgreSQL into Cassandra  
- Auditing and change-tracking  
- Event-driven microservices  

---

## 🖼️ Architecture

```mermaid
flowchart LR
    A[PostgreSQL Database] -->|Data Changes| B(Debezium Connector)
    B -->|CDC Events| C[Kafka Broker]
    C -->|Topics| D[Cassandra Sink Connector]
    D --> E[Cassandra Database]
    C --> F[Other Consumers]
    F --> F1[Analytics Dashboard]
    F --> F2[Data Lake / Warehouse]
    F --> F3[Microservices]
    E --> G[Grafana Visualization]
```

---

## 📝 Notes
- Make sure your `.env` file is correctly set up before running.  
- `.env` is ignored via `.gitignore` to keep secrets out of version control.  
- If `.env` was pushed before, remove it from GitHub history (see [GitHub docs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)).  

---

## 📌 Next Steps
- Build custom consumers for data processing.  
- Automate pipeline deployment with CI/CD.  
- Extend to multiple source & sink systems.  
