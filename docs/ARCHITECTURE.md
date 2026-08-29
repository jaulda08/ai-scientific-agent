# Architecture

## System Overview

The Scientific Agent system is built on a modular, extensible architecture that separates concerns into distinct layers:

```
┌─────────────────────────────────────────┐
│         API Layer (FastAPI)             │
├─────────────────────────────────────────┤
│         Agent Orchestration             │
│  ┌──────────────────────────────────┐   │
│  │    Scientific Agent Core         │   │
│  │  - Task Planning & Execution     │   │
│  │  - Memory Management             │   │
│  │  - Skill Coordination            │   │
│  └──────────────────────────────────┘   │
├─────────────────────────────────────────┤
│  Skills Layer      │ LLM Layer │ DB Layer│
│  ┌──────────────┐  │ ┌──────┐ │ ┌──────┐│
│  │ Biology      │  │ │OpenAI│ │ │PubMed││
│  │ Chemistry    │  │ │      │ │ │      ││
│  │ Physics      │  │ │Local │ │ │UniProt││
│  │ Astronomy    │  │ │Model │ │ │PDB   ││
│  └──────────────┘  │ └──────┘ │ └──────┘│
└─────────────────────────────────────────┘
```

## Core Components

### 1. Agent Core (`src/core/agent.py`)
- Central orchestrator for scientific tasks
- Manages workflow execution
- Coordinates with skills and LLM
- Handles error recovery

### 2. Memory System (`src/core/memory.py`)
- Stores task history
- Maintains execution context
- Enables task resumption
- Provides memory summary and retrieval

### 3. Task Executor (`src/core/executor.py`)
- Executes individual tasks with timeout protection
- Handles asynchronous operations
- Manages resource allocation

### 4. Skills Layer (`src/skills/`)
- Modular, domain-specific capabilities
- Each skill inherits from `BaseSkill`
- Domains: Biology, Chemistry, Physics, Astronomy

### 5. LLM Integration (`src/llm/`)
- Pluggable LLM backends
- Support for OpenAI, local models
- Configurable parameters

### 6. Database Integration (`src/databases/`)
- Connectors to 100+ scientific databases
- Unified query interface
- Result parsing and caching

### 7. API Layer (`src/api/`)
- RESTful API using FastAPI
- Async request handling
- Request validation with Pydantic

## Data Flow

1. **User Input** → API receives task request
2. **Planning** → Agent creates execution plan
3. **Decomposition** → Task broken into steps
4. **Skill Execution** → Individual skills execute
5. **LLM Coordination** → LLM guides complex decisions
6. **Database Queries** → Scientific data retrieval
7. **Result Synthesis** → Combine results
8. **Memory Store** → Save for future reference
9. **Response** → Return to user

## Extensibility Points

### Adding New Skills
```python
from src.skills.base import BaseSkill

class NewSkill(BaseSkill):
    def execute(self, **kwargs):
        # Implementation
        pass
```

### Adding New LLM Backend
```python
from src.llm.base import BaseLLM

class NewLLM(BaseLLM):
    def generate(self, prompt):
        # Implementation
        pass
```

### Adding New Database
```python
from src.databases.base import BaseDatabase

class NewDatabase(BaseDatabase):
    def query(self, query_string):
        # Implementation
        pass
```
