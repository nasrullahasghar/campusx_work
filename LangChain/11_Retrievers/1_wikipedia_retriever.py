import wikipedia
from langchain_community.retrievers import WikipediaRetriever

wikipedia.set_user_agent(
    "LangChainLearning/1.0 (contact: nasrullahasghar897@gmail.com)"
)

# Initialize retriever
retriever = WikipediaRetriever(
    top_k_results=2,
    lang='en',
)

query = "Historic Places in Pakistan"
docs = retriever.invoke(query)

for i, doc in enumerate(docs):
    print(f"\n---- Result {i+1} ----")
    print(f"Title: {doc.metadata.get('title', 'Unknown')}")
    print(f"---- Content ----\n{doc.page_content}")