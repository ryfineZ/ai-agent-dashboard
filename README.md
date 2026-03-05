# AI Agent Dashboard

Real-time monitoring for AI agents.

## 🌟 Features

- **📊 System Monitoring**: CPU, Memory, Disk usage in real-time
- **🤖 Agent Management**: Register, monitor, and manage AI agents
- **📋 Task Tracking**: Track task progress and completion
- **🔌 WebSocket**: Real-time updates without polling
- **📈 Metrics**: Historical metrics and performance data

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| **Backend** | FastAPI + SQLAlchemy + WebSocket |
| **Frontend** | Next.js 15 + React 19 + TailwindCSS |
| **Database** | SQLite (dev) / PostgreSQL (prod) |
| **Monitoring** | psutil |

## 📦 Installation

### Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start server
python run.py
```

Backend will be available at `http://localhost:8002`

### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will be available at `http://localhost:3000`

## 🔌 API Endpoints

### System

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/system` | Get system stats |
| GET | `/health` | Health check |
| WS | `/ws` | WebSocket real-time updates |

### Agents

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/agents/` | Register new agent |
| GET | `/api/agents/` | List all agents |
| GET | `/api/agents/{id}` | Get agent details |
| PUT | `/api/agents/{id}/status` | Update agent status |
| DELETE | `/api/agents/{id}` | Delete agent |

### Tasks

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/tasks/` | Create new task |
| GET | `/api/tasks/` | List all tasks |
| PUT | `/api/tasks/{id}/progress` | Update task progress |

## 📊 Project Stats

| Category | Count |
|----------|-------|
| Backend Files | 8 |
| Frontend Files | 6 |
| API Endpoints | 8 |

## 📄 License

MIT
