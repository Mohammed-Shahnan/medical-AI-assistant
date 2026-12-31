import os
import time
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from pinecone import Pinecone, ServerlessSpec
from logger import logger


load_dotenv()


def process_and_store_pdfs(file_paths):
    pinecone_env = os.getenv("PINECONE_ENV", "us-east-1")
    index_name = os.getenv("PINECONE_INDEX_NAME", "medical-index")
    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001", output_dimensionality=768
    )

    all_docs = []

    for path in file_paths:
        all_docs.extend(PyPDFLoader(path).load())

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(all_docs)
    logger.info(f"Split {len(file_paths)} PDF(s) into {len(chunks)} chunks.")
    if not chunks:
        raise ValueError("No test found in the PDF")

    pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
    existing = [idx.name for idx in pc.list_indexes()]
    if index_name not in existing:
        pc.create_index(
            name=index_name, dimension=768, metric="cosine",
            spec=ServerlessSpec(cloud="aws", region=pinecone_env))
        while not pc.describe_index(index_name).status['ready']:
            time.sleep(1)

    index = pc.Index(index_name)
    values = embeddings.embed_documents([c.page_content for c in chunks])

    vectors = []
    for i, (chunk, value) in enumerate(zip(chunks, values)):
        metadata = {
            "text": chunk.page_content,
            "source": chunk.metadata.get("source", "unknown"),
            "page": chunk.metadata.get("page", 0)

        }

        vectors.append((f"chunk-{i}-{int(time.time())}", value, metadata))

    index.upsert(vectors=vectors, batch_size=100)
    logger.info(f"Upserted {len(vectors)} vectors to '{index_name}'.")
    return len(vectors)
