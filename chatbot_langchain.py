from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage,HumanMessage

model_name = "llama3.2:latest"
llm = ChatOllama(model=model_name)



messages = [SystemMessage("you are a freindly assistant.")]
while True:
    user_prompt = input("you:")
    if user_prompt == "bye" :
        break
    user = HumanMessage(user_prompt)
    messages.append(user)
    
    response = llm.invoke(messages).content
    print("Assistant:",response)
    assist_prompt = SystemMessage(response)
    messages.append(assist_prompt)

