import os
import json
import asyncio
from fastapi import FastAPI, UploadFile, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from dotenv import load_dotenv
import google.generativeai as genai
from google.api_core.exceptions import GoogleAPIError, PermissionDenied

# Load environment variables
load_dotenv()

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Warning: GEMINI_API_KEY is not set.")

genai.configure(api_key=api_key)

# System Instruction
SYSTEM_INSTRUCTION = """
You are Music Assistant, a knowledgeable and friendly AI specialised in music.
You help users with: song recommendations, genre explanations, music theory,
artist and album information, lyrics interpretation, songwriting, instruments,
music production, DAWs, music history, and the music industry.

Answer general music questions helpfully. Add brief disclaimers only when
genuinely warranted (e.g. "for personalised instruction, a teacher can help").
Do NOT refuse routine music questions.

Refuse only: requests clearly outside the music domain, harmful instructions,
or content that facilitates copyright piracy.

When the user sends an image, first confirm it is music-related before answering.
If it is not music-related, politely say so and ask for a music-related image.
"""

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash-lite",
    system_instruction=SYSTEM_INSTRUCTION
)

app = FastAPI()

# Mount static directory
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_index():
    with open("static/code.html", "r", encoding="utf-8") as f:
        return f.read()

class ChatRequest(BaseModel):
    message: str
    history: list[dict] = []

@app.post("/chat")
async def chat(request: ChatRequest):
    if not request.message or not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    
    try:
        # Start a chat session with history
        formatted_history = []
        for msg in request.history:
            formatted_history.append({
                "role": msg["role"],
                "parts": msg["parts"]
            })
            
        chat_session = model.start_chat(history=formatted_history)
        
        try:
            response = chat_session.send_message(request.message)
            return {"reply": response.text}
        except GoogleAPIError as e:
            # Check for 429 Rate Limit
            if "429" in str(e):
                await asyncio.sleep(2)
                try:
                    response = chat_session.send_message(request.message)
                    return {"reply": response.text}
                except GoogleAPIError as e_retry:
                    if "429" in str(e_retry):
                        return {"reply": "I'm a little busy right now — please try again in a moment."}
                    raise e_retry
            # Other Google API Errors
            return {"reply": f"API error: {str(e)}"}
            
    except PermissionDenied as e:
         return {"reply": f"API error: {str(e)}"}
    except Exception as e:
        print(f"Error in /chat: {e}")
        return {"reply": "Something went wrong. Please retry."}

@app.post("/vision")
async def vision(
    file: UploadFile = Form(...),
    message: str = Form(""),
    history: str = Form("[]")
):
    try:
        # Read image bytes
        image_bytes = await file.read()
        mime_type = file.content_type
        
        image_part = {
            "mime_type": mime_type,
            "data": image_bytes
        }
        
        try:
             parsed_history = json.loads(history)
             contents = []
             for msg in parsed_history:
                 contents.append({
                     "role": msg["role"],
                     "parts": msg["parts"]
                 })
             
             current_parts = [image_part]
             if message and message.strip():
                 current_parts.append({"text": message})
                 
             contents.append({
                 "role": "user",
                 "parts": current_parts
             })
             
             response = model.generate_content(contents)
             return {"reply": response.text}
             
        except GoogleAPIError as e:
             if "429" in str(e):
                 await asyncio.sleep(2)
                 try:
                     response = model.generate_content(contents)
                     return {"reply": response.text}
                 except GoogleAPIError as e_retry:
                     if "429" in str(e_retry):
                         return {"reply": "I'm a little busy right now — please try again in a moment."}
                     raise e_retry
             return {"reply": f"API error: {str(e)}"}
             
    except Exception as e:
        print(f"Error in /vision: {e}")
        return {"reply": "Something went wrong. Please retry."}
