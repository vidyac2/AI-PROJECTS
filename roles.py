import ollama

model_item = "llama3.2:latest"

message = [
    {
        "role": "system",
        "content": "you are a college professor. reply in one line"
    },
    {
        "role": "user",
        "content": "explane davanagere city and which is famous food"
    }
] 

responses = ollama.chat(model = model_item , messages=message)
print(responses.message.content)