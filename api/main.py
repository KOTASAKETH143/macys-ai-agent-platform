from fastapi import FastAPI
from pydantic import BaseModel
from agent.agent import MacysAIAgent

app = FastAPI(
    title="Macy's AI Agent API",
    description="Backend service for Macy's retail AI agent",
    version="1.0.0"
)

agent = MacysAIAgent()

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    response: str

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/query", response_model=QueryResponse)
def query_agent(request: QueryRequest):
    result = agent.run(request.query)
    return {"response": result}
