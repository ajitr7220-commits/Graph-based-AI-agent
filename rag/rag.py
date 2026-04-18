import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# 1. Load file
loader = TextLoader("data.txt")
documents = loader.load()

# 2. Split into chunks
text_splitter = CharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50
)
docs = text_splitter.split_documents(documents)

# 3. Create embeddings
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# 4. Store in vector DB
db = Chroma.from_documents(docs, embedding)

# 5. Create retriever
retriever = db.as_retriever()

# 🔥 FUNCTION TO USE IN AGENT
def get_rag_context(query):
    results = retriever.invoke(query)

    print("\n🔍 Retrieved Docs:")
    for r in results:
        print(r.page_content)

    return "\n".join([r.page_content for r in results])



