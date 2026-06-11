# RAG Query Extension Interface

Provides customized query interfaces for different agents with independent business logic exposed through vector_service.

## Directory Structure

```
extensions/
├── __init__.py
├── agent_queries.py      # Agent-specific query logic
├── custom_search.py      # Custom search functionality
└── README.md            # This document
```

## New Interfaces

### 1. Agent-Specific Search
- **Path**: `/agent/{agent_type}/search`
- **Method**: POST
- **Description**: Provides customized search for specific agents

**Supported Agent Types**:
- `mum`: Supports `domain` parameter
- `3gpp`: Supports `release`, `spec_type` parameters
- `isac`: Basic search
- `realbox`: Basic search

### 2. Multi-Agent Search
- **Path**: `/search/multi`
- **Method**: POST
- **Description**: Search across multiple agents simultaneously

### 3. Filtered Search
- **Path**: `/search/filtered`
- **Method**: POST
- **Description**: Precise search based on metadata filters

### 4. Enhanced Basic Search
- **Path**: `/search`
- **Method**: POST
- **Description**: Enhanced basic search with optional scoring and threshold filtering

## Usage

1. Start service: `python vector_service.py`
2. Refer to example code in `examples/extended_usage.py`
3. Business logic is maintained independently in the `extensions/` directory

## Extension Guide

- Add new agent-specific logic in `agent_queries.py`
- Add new search functionality in `custom_search.py`
- Add corresponding API endpoints in `vector_service.py`