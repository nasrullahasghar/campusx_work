from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

# Step 1: Your Source Documents
documents = [ 
    Document(page_content="LangChain help developers to build LLM applications"),
    Document(page_content="Chroma is a vector database optimized for LLM-based search"),
    Document(page_content="Embeddings convert text into high dimensional vectors"),
    Document(page_content="HuggingFace provides powerfull embedding models")
]

# Step 2: Initialize embedding model
embedding_model = HuggingFaceEmbeddings(model_name='all-MiniLM-L6-v2')

# Step 3: Create Chroma vectorstore in memory
vectorstore = Chroma.from_documents(
    documents = documents,
    embedding = embedding_model,
    collection_name='my_collection'
)

# Step 4: Convert Vectorstore into a retriever
retriever = vectorstore.as_retriever(search_kwargs={"k":2})

query = "What is Chroma use for?"
results = retriever.invoke(query)

for i, result in enumerate(results):
    print(f"\n---- Result {i+1} ----")
    print(f"---- Content ----\n{result.page_content}")