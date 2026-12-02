from duckduckgo_search import DDGS
import wikipedia


# ---------- WIKIPEDIA SEARCH ----------
def search_wikipedia(query):

    try:
        result = wikipedia.summary(query, sentences=2)
        return result

    except:
        return None


# ---------- INTERNET SEARCH ----------
def search_internet(query):

    try:

        with DDGS() as ddgs:

            results = ddgs.text(query, max_results=3)

            answers = []

            for r in results:
                answers.append(r["body"])

            return " ".join(answers)

    except:
        return None