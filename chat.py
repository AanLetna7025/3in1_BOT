from fastapi import FastAPI, Form
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")

genai.configure(api_key=api_key)
model = genai.GenerativeModel(model)

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
    return FileResponse("static/index.html")

@app.get("/chat")
async def chat_page():
    return FileResponse("static/chat.html")

@app.get("/grammar")
async def grammar_page():
    return FileResponse("static/grammar.html")

@app.get("/summarize")
async def summarize_page():
    return FileResponse("static/summarize.html")


@app.post("/chat")
async def chat(prompt: str = Form(...)):
    try:
        response = model.generate_content(prompt)
        return JSONResponse(content={"response": response.text})
    except Exception as e:
        return JSONResponse(content={"response": f"Error: {str(e)}"})


@app.post("/grammar")
async def grammar(text: str = Form(...)):
    try:
        response = model.generate_content(f"Correct the grammar:\n{text}")
        return JSONResponse(content={"response": response.text})
    except Exception as e:
        return JSONResponse(content={"response": f"Error: {str(e)}"})


@app.post("/summarize")
async def summarize(text: str = Form(...)):
    try:
        response = model.generate_content(f"Summarize this text:\n{text}")
        return JSONResponse(content={"response": response.text})
    except Exception as e:
        return JSONResponse(content={"response": f"Error: {str(e)}"})
