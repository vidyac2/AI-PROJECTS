from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

model_name = "llama3.2:latest"
llm= ChatOllama(model=model_name)
passer = StrOutputParser()

articole ="""Dasara (also spelled Dussehra or Vijayadashami) is a major Hindu 
festival celebrating the victory of good over evil, observed on the tenth day 
of the waxing moon in the Hindu month of Ashvina (usually September or October).
 It wraps up nine days of Navratri or Durga Puja and sets the stage for Diwali about 20 days later"""

#lcel
chain_1 = ChatPromptTemplate.from_template("explain in 2 lines:\n{text}")  | llm | passer
chain_2 = ChatPromptTemplate.from_template("write 3 hashtags about :\n{text}") | llm | passer
chain_3 = ChatPromptTemplate.from_template("give 2 quize question about :\n{text}") | llm | passer


parallel = RunnableParallel(explain = chain_1, hashtags = chain_2, quize = chain_3)
result = parallel.invoke({"text":articole})
for key,value in result.items():
    print(key ,":\n\t",value)












