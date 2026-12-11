from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

model_name = "llama3.2:latest"

prompt_temp = ChatPromptTemplate.from_messages([
    ("system","you are a freiendly {system} tetcher ,explain in 100  simple words "),("user","{user_prompt}")
])

llm= ChatOllama(model=model_name)
passer = StrOutputParser()

chain = RunnableSequence(prompt_temp,llm,passer)
for chunk in chain.invoke({"system":"kannada","user_prompt":"explane kannada meaning "}):
    print(chunk,end="",flush=True)



 





