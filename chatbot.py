import os
from langchain.chains import RetrievalQA
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

os.environ["OPENAI_API_KEY"] = "apikey"

# loading documents
def load_document(file_path):
    if file_path.endswith(".pdf"):
        loader = PyPDFLoader(file_path)
    else:
        loader = TextLoader(file_path)
    return loader.load()

#splitting text
def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    return splitter.split_documents(docs)

# vector db
def create_vector_store(chunks):
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    return FAISS.from_documents(chunks, embeddings)

#retrieval and response
def create_qa_chain(vectorstore):
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 8})
    qa = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
    return qa

def main():
    file_path = "resume.pdf"
    docs = load_document(file_path)
    chunks = split_docs(docs)
    vectorstore = create_vector_store(chunks)
    qa_chain = create_qa_chain(vectorstore)

    while True:
        query = input("Ask a query: ")
        if query.lower() == "exit":
            break
        result = qa_chain.invoke({"query": query})
        print("Answer:", result["result"])

if __name__ == "__main__":
    main()