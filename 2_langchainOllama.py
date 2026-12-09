from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage,HumanMessage

message = [ SystemMessage("you ara a 2nd class student"),HumanMessage("what is ai?explain in one line")]

model_name = "llama3.2:latest"

temperatures = [0,0.5,1,1.5,2]
for temp in temperatures:
    llm = ChatOllama(model=model_name ,temperature=0.8)
    response = llm.invoke( message )
    response = response.content
    print(f"temperature :{temp} \t assistance : {response}")