## Tool Calling AI Agent


```
+------------------+
|                  |
|  User (Terminal) |
|                  |
+--------+---------+
         |
         | Commands (e.g., 'run', 'docker exec')
         v
+-----------------------+
|                       |
|   ai-agent Container  |
| (LangChain Agent / Python) |
+-----------+-----------+
            |
            | 1. LLM Calls (Text to Model)
            | 2. Tool Calls (JSON to API)
            v
+-----------+-----------+        +---------------------+
|                       |        |                     |
|  ollama Container     |<------>|  smallthinker Model |
| (LLM Server)          |        | (within ollama)     |
+-----------------------+        +---------------------+
            ^
            | (LLM Responses)
            |
            v
+-----------+-----------+
|                       |
|  asset-api Container  |
| (FastAPI Application) |
+-----------+-----------+
            |
            | (Registers data, e.g., to a DB - implicit)
            v
+-----------------------+
|                       |
|   (Persistent Data    |
|    Storage - e.g.,    |
|    Volume/Database)   |
+-----------------------+
```

### 🛠️ Tech Stack

| Category | Tool |
| :--- | :--- |
| **LLM Runtime** | Ollama (`smallthinker` model) |
| **Framework** | LangChain (Agent & Tools) |
| **Backend** | FastAPI / Uvicorn |
| **Runtime** | Python 3.11-slim |
| **Infrastructure** | Docker & Docker Compose |


### Local Setup

```bash
# 1. Build and start all services in the background
docker-compose up --build -d

# 2. Pull the required model into the Ollama container 
# (This step is mandatory the first time you run the project)
docker exec -it ollama ollama pull smallthinker

# 3. Command
docker exec -it ai-agent python -c "from agent import agent_executor; agent_executor.invoke({'input': 'Register a Samsung 4K Monitor with asset ID MON-101 located in the New York office'})"

# 4. Verification
docker-compose logs --tail=10 asset-api

```