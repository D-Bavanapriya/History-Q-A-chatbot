import wikipedia

def get_wikipedia_summary(query):
    try:
        wikipedia.set_lang("en")

        # Clean query
        query = (
            query.lower()
            .replace("explain", "")
            .replace("tell me about", "")
            .replace("what is", "")
            .replace("what was", "")
            .replace("who is", "")
            .replace("who was", "")
            .strip()
        )

        # 🔥 Improve search accuracy
        search_results = wikipedia.search(query)

        if not search_results:
            return "No relevant information found on Wikipedia."

        # ✅ Always take BEST match (first result)
        try:
            return wikipedia.summary(search_results[0], sentences=3)
        except wikipedia.exceptions.DisambiguationError as e:
            # pick first valid option
            return wikipedia.summary(e.options[0], sentences=3)
        except:
            pass

        # fallback loop
        for result in search_results[:5]:
            try:
                return wikipedia.summary(result, sentences=3)
            except:
                continue

        return "No clear summary found."

    except Exception as e:
        print("Wikipedia Error:", e)
        return "⚠️ Wikipedia service temporarily unavailable."