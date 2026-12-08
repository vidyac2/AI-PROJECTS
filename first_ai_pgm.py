import ollama

model_item = "llama3.2:latest"
prompt = "explain ai like common pepole"
response = ollama.generate(model=model_item, prompt=prompt)
print(response.response)