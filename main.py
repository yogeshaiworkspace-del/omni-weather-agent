from fastapi import FastAPI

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
        "url": "https://web-production-8d574405.up.railway.app",
        "provider": {
            "organization": "Demo"
        },
        "defaultInputModes": [
            "text"
        ],
        "defaultOutputModes": [
            "text"
        ],
        "capabilities": {
            "streaming": False
        },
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
