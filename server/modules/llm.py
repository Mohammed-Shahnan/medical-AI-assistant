import os
import dotenv
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import RetrievalQA
from langchain_groq import ChatGroq


dotenv.load_dotenv()


def get_llm():
    return ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model="openai/gpt-oss-120b",
        temperature=0.2
    )


def get_medical_prompt():
    template = """You are a specialized Medical AI Assistant.
Use the following context snippets from uploaded medical documents to answer the question.
If you do not know the answer based on the provided context, state clearly: "I cannot find relevant information in the uploaded medical documents."
Do not make up facts or provide unverified medical advice outside the context.


Context:
{context}

Question:
{question}

Helpful Answer:"""
    return PromptTemplate(template=template, input_variables=["context", "question"])


def get_llm_chain(retriever):
    return RetrievalQA.from_chain_type(
        llm=get_llm(),
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True,
        chain_type_kwargs={"prompt": get_medical_prompt()}

    )
