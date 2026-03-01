import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def get_model():
    # 'gemini-2.5-flash' is the stable standard as of March 2026
    # If this still fails, try "gemini-flash-latest"
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash", 
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        version="v1", 
        temperature=0.7
    )