import ollama
model_item = "llama3.2:latest"

message = [
    {
        "role":"system","content":"you are a freindly assistant."
    }
]

while True:
    user_prompt = input("you:")
    if user_prompt == "bye":
        break
    user_role = {"role":"user" , "content": user_prompt}

    message.append(user_role)

    responses = ollama.chat(model = model_item , messages = message)

    responses = responses.message.content
    print("Assistant:",responses)
    assistant_role = {"role":"system","content":responses}
    message.append(assistant_role)
