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
        "protocolVersion": "1.0",
        "name": "Weather Agent",
        "description": "A2A compatible weather assistant",
        "version": "1.0.0",
        "provider": {
            "organization": "Demo"
        },
        "supportedInterfaces": [
            {
                "url": "https://web-production-8d574405.up.railway.app/rpc",
                "protocolBinding": "JSONRPC",
                "protocolVersion": "1.0"
            }
        ],
        "capabilities": {
            "streaming": False,
            "pushNotifications": False
        },
        "defaultInputModes": [
            "text/plain"
        ],
        "defaultOutputModes": [
            "text/plain"
        ],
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
        ]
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
