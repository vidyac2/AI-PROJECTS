from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

model_name = "llama3.2:latest"


prompt_temp = ChatPromptTemplate.from_messages([
    ("system","you are a freiendly {system} tetcher ,explain in 100  simple words "),("user","{user_prompt}")
])
prompt = prompt_temp.invoke({"system":"kannada","user_prompt":"explane kannada meaning "})

llm = ChatOllama(model=model_name)
response = llm.invoke(prompt)

passer = StrOutputParser()
response = passer.invoke(response)
print(response)
