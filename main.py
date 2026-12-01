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
        "description": "Sample A2A Weather Agent",
        "version": "1.0.0",
        "url": "https://placeholder",
        "skills": [
            {
                "id": "weather",
                "name": "Weather Lookup",
                "description": "Provides weather information"
            }
        ]
    }
