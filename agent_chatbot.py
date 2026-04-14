from transformers import pipeline
import wikipedia
import math

# ✅ Simple working model
pipe = pipeline("text-generation", model="gpt2", max_new_tokens=100)

# Wikipedia Tool
def wiki_tool(query):
    try:
        return wikipedia.summary(query, sentences=2)
    except:
        return "No result found"

# Calculator Tool
def calculator_tool(query):
    try:
        return str(eval(query, {"__builtins__": None}, {"sqrt": math.sqrt}))
    except:
        return None

# Smart Router
def chatbot(query):
    # If math detected → use calculator
    if any(op in query for op in ["+", "-", "*", "/", "sqrt"]):
        result = calculator_tool(query)
        if result:
            return "Answer: " + result

    # If "who/what" → Wikipedia
    if any(word in query.lower() for word in ["who", "what", "tell", "about"]):
        return wiki_tool(query)

    # Otherwise → GPT2
    response = pipe(query)[0]["generated_text"]
    return response

# Chat loop
while True:
    user_input = input("\nAsk something: ")

    if user_input.lower() == "exit":
        print("Goodbye 👋")
        break

    answer = chatbot(user_input)
    print("\nAI:", answer)