from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from emergentintegrations.llm.chat import LlmChat, UserMessage

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Chat Request Model
class ChatRequest(BaseModel):
    prompt: str
    session_id: str = "default-session"

@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "Vybly Backend Running"}

@app.get("/")
async def root():
    return {"message": "Welcome to Vybly API"}

@app.post("/api/chat")
async def chat_endpoint(request: ChatRequest):
    try:
        api_key = os.getenv("EMERGENT_LLM_KEY")
        if not api_key:
            raise HTTPException(status_code=500, detail="LLM Key not configured")

        # Initialize LlmChat
        chat = LlmChat(
            api_key=api_key,
            session_id=request.session_id,
            system_message="""You are Vybly, an expert AI coding assistant for students. 
            Your goal is to generate clean, educational, and 'vibey' code.
            When asked to build something, provide the full code in a single code block if possible, 
            or explain it clearly. Focus on React/Tailwind for frontend and Python for backend if unspecified.
            Keep the tone encouraging, cool, and helpful."""
        ).with_model("openai", "gpt-5.2")

        user_message = UserMessage(text=request.prompt)
        response = await chat.send_message(user_message)
        
        # Handle response format (some versions return string, others object)
        final_text = response.text if hasattr(response, "text") else str(response)
        
        return {"code": final_text}

    except Exception as e:
        print(f"Error in chat generation: {e}")
        raise HTTPException(status_code=500, detail=str(e))
