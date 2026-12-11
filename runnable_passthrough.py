from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


llm= ChatOllama(model="llama3.2:latest")
passer = StrOutputParser()
question_prompt_temp =ChatPromptTemplate.from_template("explain in three lines:{question}")
rate_prompt_temp =ChatPromptTemplate.from_template(
    "question:{question}\nAnswer:{answer}\n\n"
    "rate how clear the answer is for a 15_year-old from 1 to 10,with one line of feedback."
)

explain_chin = question_prompt_temp | llm | passer


feedback_chain = RunnablePassthrough.assign(answer = explain_chin) | rate_prompt_temp | llm |passer
print(feedback_chain.invoke({"question":"what is gravity ?"}))







