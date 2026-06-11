# Vector Store HTTP Service

A high-performance HTTP API service for FAISS vector stores, supporting multiple agent types with automatic preloading and ChromaDB-compatible interface.

## Features

- **Multi-Agent Support**: Manage vector stores for multiple agent types (mum, cat, capacity, etc.)
- **HTTP API**: RESTful interface for remote vector similarity search
- **Auto Preloading**: Automatically loads all configured vector stores on startup
- **ChromaDB Compatible**: Provides ChromaDB-like client interface
- **Health Monitoring**: Built-in health checks and service status monitoring
- **Progress Tracking**: Real-time loading progress display

## Quick Start

### 1. Deploy Service
```bash
./deploy.sh
```

### 2. Start Service

#### Foreground Mode (Default)
```bash
# Default configuration
./start_service.sh

# Custom configuration
./start_service.sh --host 0.0.0.0 --port 8009 --workers 2 --threads 4
```

#### Background Mode
```bash
# Start in background
./start_service.sh --daemon

# Background with custom configuration
./start_service.sh --daemon --workers 4 --threads 2

# Check process
ps aux | grep start_vector_service

# View logs
tail -f vector_service.log
```

## Configuration

Edit `config/solugen.json`:

```json
{
    "mum": {
        "embedding_url": "10.163.233.107:11436",
        "embedding_model": "nomic-embed-text",
        "local_embedding_vector_path": "/path/to/mum/vectors"
    }
}
```

## API Endpoints

### Vector Search
```http
POST /search
Content-Type: application/json

{
    "query": "search text",
    "k": 10,
    "agent_type": "mum"
}
```

**Response:**
```json
{
    "documents": [
        {
            "content": "document content",
            "metadata": {"source": "file.html"}
        }
    ],
    "success": true,
    "message": "Found 10 documents"
}
```

### Health Check
```http
GET /health
```

**Response:**
```json
{
    "status": "healthy",
    "service": "vector-store"
}
```

### List Agents
```http
GET /agents
```

**Response:**
```json
{
    "agents": ["mum", "cat", "capacity", "capws", "coco", "3gpp", "realbox"],
    "loaded_agents": ["mum", "cat", "capacity"],
    "total_loaded": 3
}
```

### Warmup Service
```http
POST /warmup
```

**Response:**
```json
{
    "success": true,
    "message": "Warmed up 7 vector stores",
    "loaded_agents": ["mum", "cat", "capacity", "capws", "coco", "3gpp", "realbox"]
}
```

## Client Usage

### ChromaDB-Style Client
```python
from examples.faiss_http_client import FaissHttpClient

# Create client
client = FaissHttpClient(host="localhost", port=8009)

# Health check
if client.heartbeat():
    print("Service is healthy")

# Get collection
collection = client.get_collection("mum")

# Search
results = collection.similarity_search("query text", k=10)
```

### Simple Client
```python
from vector_client import VectorStoreClient

client = VectorStoreClient("http://localhost:8009")
documents = client.similarity_search("query", k=10, agent_type="mum")
```

## File Structure

```
solu_rag/
├── vector_service.py          # Main HTTP service
├── start_vector_service.py    # Service startup script
├── deploy.sh                 # Deployment script
├── start_service.sh          # Service start script
├── stop_service.sh           # Service stop script
├── config/
│   └── solugen.json         # Configuration file
├── examples/
│   ├── faiss_http_client.py # ChromaDB-style client
│   └── example_usage.py     # Usage examples
└── requirements.txt         # Dependencies
```

## Requirements

- Python 3.8+
- FastAPI
- Uvicorn
- LangChain
- FAISS
- Requests

## Deployment

### Prerequisites
- Vector store files must exist locally on the service machine
- Ollama embedding service must be running and accessible
- All paths in configuration must be valid

### Production Deployment
```bash
# 1. Deploy
./deploy.sh

# 2. Start with multiple workers
./start_service.sh --host 0.0.0.0 --port 8009 --workers 4 --threads 2

# 3. Verify
curl http://localhost:8009/health
```

### Service Management
```bash
# Start service (foreground)
./start_service.sh

# Start service (background)
./start_service.sh --daemon

# Stop service
./stop_service.sh

# Check status
curl http://localhost:8009/agents

# View logs (background mode)
tail -f vector_service.log

# Check running processes
ps aux | grep start_vector_service
```

## Monitoring

- **Service URL**: http://localhost:8009
- **API Documentation**: http://localhost:8009/docs
- **Health Check**: http://localhost:8009/health

## Troubleshooting

### Common Issues

1. **Vector store path not found**
   - Ensure all paths in `config/solugen.json` exist
   - Check file permissions

2. **Embedding service connection failed**
   - Verify Ollama service is running
   - Check `embedding_url` in configuration

3. **Service startup slow**
   - Large vector stores take time to load
   - Monitor loading progress in logs

### Logs
Service logs show detailed loading progress:
```
[1/7] Loading mum vector store...
[1/7] ✓ mum vector store loaded
[2/7] Loading cat vector store...
...
Vector store preloading completed: 5/7 vector stores loaded successfully
```

## Performance

- **Preloading**: All vector stores loaded on startup for fast queries
- **Multi-threading**: Configurable workers and threads for concurrent requests
- **Caching**: Embedding instances cached per agent type
- **Memory**: Vector stores kept in memory for optimal performance

## License

Internal use only.