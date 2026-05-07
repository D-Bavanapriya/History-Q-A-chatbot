from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",   # ✅ UPDATED
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

print(llm.invoke("Who was Napoleon Bonaparte?").content)