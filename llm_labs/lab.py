import ollama
MODEL = "llama3.2"

r = ollama.chat(model="llama3.2", messages=[{"role": "user", "content": "Explain what a large language model is in two sentences."}])
print(r.message.content)

print(r.prompt_eval_count)
print(r.eval_count)
number_of_words = len(r.message.content.split())
print(f"Number of words in the response: {number_of_words}")
print(f"Tokens per word: {r.eval_count / number_of_words:.2f}")

def ask(prompt, temperature=0.7):
    r = ollama.chat(model=MODEL, messages=[{"role": "user", "content": prompt}], options={"temperature": temperature})
    return r.message.content

print(ask("What is the capital of France?", temperature=0.7))
print(ask("Hello", temperature=0.7))

print("#######")
print(ask("Suggest one name for a bike shop. Answer with the name only.", temperature=0.0))
print(ask("Suggest one name for a bike shop. Answer with the name only.", temperature=0.0))
print(ask("Suggest one name for a bike shop. Answer with the name only.", temperature=0.0))
print("#######")
print(ask("Suggest one name for a bike shop. Answer with the name only.", temperature=1.5))
print(ask("Suggest one name for a bike shop. Answer with the name only.", temperature=1.5))
print(ask("Suggest one name for a bike shop. Answer with the name only.", temperature=1.5))

print(ask("My name is Alex."))
print(ask("What is my name?"))

print(ask("What is the newest version of Python you know of?"))
print(ask("What happened in the news yesterday="))

print(ask("How many r:s are there in the word strawberry?"))
print(ask("How many r:s are there in the word strawberry?"))
print(ask("How many r:s are there in the word strawberry?"))

print("strawberry".count("r"))

