from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3")

response = llm.invoke("What are ragas in Carnatic music?")

print(response.content)