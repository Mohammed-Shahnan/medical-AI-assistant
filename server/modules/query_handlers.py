from logger import logger


def execute_query(chain, question: str):
    logger.info(f"Executing query pipeline for '{question}'")
    response = chain.invoke({"query": question})

    answer = response.get("result", "No answer generated.")
    source_docs = response.get("source_documents", [])

    citations = []
    for doc in source_docs:
        citations.append({
            "source": doc.metadata.get("source", "unknown"),
            "page": doc.metadata.get("page", 0)
        })

    logger.info("Query pipeline executed successfully.")
    return {"answer": answer, "citations": citations}
