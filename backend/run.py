import uvicorn
from app.main import app

if __name__ == "__main__":
    print("🚀 Starting AI Agent Dashboard...")
    print("📍 API: http://localhost:8002")
    print("📖 Docs: http://localhost:8002/docs")
    print("WebSocket: ws://localhost:8002/ws")
    uvicorn.run(app, host="0.0.0.0", port=8002)
