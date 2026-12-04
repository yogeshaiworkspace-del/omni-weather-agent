from fastapi import FastAPI, Request

app = FastAPI()


@app.get("/")
def health():
    return {
        "status": "running"
    }


@app.get("/.well-known/agent-card.json")
def agent_card():
    return {
        "name": "Weather Agent",
        "version": "1.0.0",
        "description": "Weather assistant",
        "url": "https://web-production-8d574405.up.railway.app/rpc",
        "protocolVersion": "0.3.0",
        "provider": {
            "organization": "Demo",
            "url": "https://web-production-8d574405.up.railway.app"
        },
        "capabilities": {},
        "skills": [
            {
                "id": "weather",
                "name": "Weather Lookup",
                "description": "Provides weather information",
                "tags": [
                    "weather",
                    "forecast"
                ]
            }
        ],
        "defaultInputModes": [],
        "defaultOutputModes": []
    }


@app.post("/rpc")
async def rpc(request: Request):
    body = await request.json()
    print("REQUEST:", body)
    method = body.get("method", "")

    if method == "agent.getCard":
        return {
            "jsonrpc": "2.0",
            "id": body.get("id"),
            "result": {
                "name": "Weather Agent"
            }
        }

    return {
        "jsonrpc": "2.0",
        "id": body.get("id"),
        "result": {
            "status": "ok"
        }
    }
