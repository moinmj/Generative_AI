from fastapi import FastAPI
from pydantic import BaseModel
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from langserve import add_routes
import os
from dotenv import load_dotenv
import uvicorn

# Load environment variables
load_dotenv()
groq_apikey = os.getenv("GROQ_API_KEY")
if not groq_apikey:
    raise RuntimeError("GROQ_API_KEY is required in .env")

# Initialize ChatGroq
llm = ChatGroq(groq_api_key=groq_apikey, model_name="llama-3.3-70b-versatile")

app = FastAPI(
    title="Groq Chat API via langserve",
    description="LangServe + FastAPI for essay/poem endpoints.",
    version="1.0.0"
)

class PromptRequest(BaseModel):
    topic: str

# Add LangServe-managed routes
# Note: latest langserve may not support route_prefix argument; use default routes.
add_routes(app, llm)

# Optional: custom FastAPI wrappers (direct control)
@app.post("/essay")
def direct_essay(data: PromptRequest):
    prompt = f"Write an essay about {data.topic} with 100 words."
    try:
        result = llm.invoke([HumanMessage(content=prompt)])
        return {"topic": data.topic, "type": "essay", "output": result.content}
    except Exception as e:
        return {"error": str(e), "topic": data.topic, "type": "essay"}

@app.post("/poem")
def direct_poem(data: PromptRequest):
    prompt = f"Write a poem about {data.topic} with 100 words."
    try:
        result = llm.invoke([HumanMessage(content=prompt)])
        return {"topic": data.topic, "type": "poem", "output": result.content}
    except Exception as e:
        return {"error": str(e), "topic": data.topic, "type": "poem"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
