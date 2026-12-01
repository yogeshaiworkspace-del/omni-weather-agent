from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/")
def health():
    return {"status": "running"}

@app.get("/.well-known/agent-card.json")
def agent_card():
    return {
        "protocolVersion": "0.2.0",
        "name": "Weather Agent",
        "description": "A2A compatible weather assistant",
        "version": "1.0.0",
        "url": "https://web-production-8d574405.up.railway.app/rpc",
        "preferredTransport": "JSONRPC",
        "provider": {
            "organization": "Demo"
        },
        "capabilities": {
            "streaming": False,
            "pushNotifications": False
        },
        "skills": [
            {
                "id": "weather",
                "name": "Weather Lookup",
                "description": "Provides weather information"
            }
        ]
    }

@app.post("/rpc")
async def rpc(request: Request):
    payload = await request.json()

    return {
        "jsonrpc": "2.0",
        "id": payload.get("id", "1"),
        "result": {
            "message": "Hello from Weather Agent"
        }
    }
