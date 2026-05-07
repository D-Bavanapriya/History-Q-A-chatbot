import streamlit as st
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from openai import OpenAI

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq

from utils import get_wikipedia_summary

# =========================
# LOAD ENV
# =========================
load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# =========================
# LLM SETUP (STABLE MODELS)
# =========================

# ✅ Gemini (FIXED MODEL)
gemini_llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",   # ← works after upgrade
    google_api_key=GOOGLE_API_KEY
)

# ✅ Groq (LATEST WORKING)
groq_llm = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=GROQ_API_KEY
)

# ✅ OpenAI fallback
openai_client = OpenAI(api_key=OPENAI_API_KEY)

# =========================
# LLM FUNCTIONS
# =========================
def ask_gemini(prompt):
    return gemini_llm.invoke(prompt).content


def ask_groq(prompt):
    return groq_llm.invoke(prompt).content


def ask_openai(prompt):
    response = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


# =========================
# FALLBACK SYSTEM
# =========================
def get_ai_response(prompt):

    # 1️⃣ Gemini
    try:
        st.info("🟢 Trying Gemini...")
        result = ask_gemini(prompt)
        st.success("✅ Gemini worked")
        return result, "Gemini (Free)"
    except Exception as e:
        st.error(f"❌ Gemini failed: {e}")

    # 2️⃣ Groq
    try:
        st.info("🟢 Trying Groq...")
        result = ask_groq(prompt)
        st.success("✅ Groq worked")
        return result, "Groq (Free)"
    except Exception as e:
        st.error(f"❌ Groq failed: {e}")

    # 3️⃣ OpenAI
    try:
        st.info("🟢 Using OpenAI fallback...")
        result = ask_openai(prompt)
        return result, "OpenAI (Paid)"
    except Exception as e:
        return f"⚠️ All models failed: {e}", "None"


# =========================
# STREAMLIT UI
# =========================
st.title("📜 History Q&A Chatbot")
st.write("Ask about historical events and personalities.")

query = st.text_input("🔍 Enter your question:")

if st.button("Get Answer"):

    if query.strip() == "":
        st.warning("Please enter a question")

    else:
        # =========================
        # CLEAN QUERY
        # =========================
        clean_query = (
            query.lower()
            .replace("explain", "")
            .replace("tell me about", "")
            .replace("what is", "")
            .replace("what was", "")
            .replace("who is", "")
            .replace("who was", "")
            .strip()
        )

        # =========================
        # WIKIPEDIA CONTEXT
        # =========================
        with st.spinner("Fetching from Wikipedia..."):
            context = get_wikipedia_summary(clean_query)

        if "No" in context or "Error" in context or "⚠️" in context:
            st.warning("⚠️ Wikipedia not found. Using AI knowledge.")
            context = "Use general historical knowledge."

        st.subheader("📚 Wikipedia Context")
        st.write(context)

        # =========================
        # PROMPT
        # =========================
        prompt = f"""
        You are a history expert.

        Answer clearly with:
        - Explanation
        - Important dates
        - Key facts

        Context:
        {context}

        Question:
        {query}
        """

        # =========================
        # AI RESPONSE
        # =========================
        with st.spinner("Generating answer..."):
            answer, model_used = get_ai_response(prompt)

        st.subheader("🤖 AI Answer")
        st.write(answer)
        st.caption(f"Model used: {model_used}")


# =========================
# SIDEBAR
# =========================
st.sidebar.title("About")
st.sidebar.write(
    "History chatbot using Wikipedia + multi-LLM fallback "
    "(Gemini → Groq → OpenAI)."
)