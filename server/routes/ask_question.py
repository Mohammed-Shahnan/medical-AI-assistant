import os
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from langchain_pinecone import PineconeVectorStore
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from pinecone import Pinecone
from modules.llm import get_llm_chain
from modules.query_handlers import execute_query
from logger import logger

router = APIRouter()


class QuestionRequest(BaseModel):
    question: str


@router.post("/ask")
async def ask_question(payload: QuestionRequest):
    try:
        question = payload.question
        logger.info(f"Received HTTP question request: '{question}'")

        index_name = os.getenv("PINECONE_INDEX_NAME", "medical-index")
        embeddings = GoogleGenerativeAIEmbeddings(
            model="gemini-embedding-001", output_dimensionality=768)
        pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
        index = pc.Index(index_name)

        vectorstore = PineconeVectorStore(
            index=index, embedding=embeddings, text_key="text")
        retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

        chain = get_llm_chain(retriever)
        return execute_query(chain, question)
    except Exception as e:
        logger.exception("Error in /ask endpoint.")
        raise HTTPException(status_code=500, detail=str(e))
