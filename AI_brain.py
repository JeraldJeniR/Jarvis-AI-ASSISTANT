import wikipedia
import requests

# ---------- AI BRAIN ----------
def ask_ai(question):

    # ❌ Gemini removed (to avoid errors)

    # ---------- LOCAL AI (OLLAMA PRIMARY) ----------
    try:
        local_reply = ask_local_ai(question)
        if local_reply:
            return local_reply

    except Exception as e:
        print("Local AI error:", e)

    # ---------- WIKIPEDIA FALLBACK ----------
    try:
        summary = wikipedia.summary(question, sentences=2)
        return summary

    except Exception as e:
        print("Wikipedia error:", e)
        return "Sorry boss, I couldn't find an answer right now."


# ---------- OLLAMA FUNCTION ----------
def ask_local_ai(question):

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "phi",   # 🔥 lightweight model
                "prompt": f"You are Jarvis, a smart AI assistant. Keep answers short.\nUser: {question}\nJarvis:",
                "stream": False
            }
        )

        return response.json()["response"]

    except Exception as e:
        print("Ollama error:", e)
        return None