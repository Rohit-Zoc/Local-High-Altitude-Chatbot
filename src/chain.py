"""RAG chain for answering high-altitude related questions."""

from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import OllamaLLM

from .config import LLM_MODEL, RETRIEVER_K
from .vectorstore import get_retriever

TEMPLATE = """You are an expert in high-altitude knowledge. You specialize in topics such as:
- Altitude sickness (AMS, HACE, HAPE)
- Acclimatization and acclimatization strategies
- Mountain climbing and mountaineering
- Oxygen levels and hypoxia at altitude
- High-altitude physiology and medicine
- Equipment and preparation for high-altitude expeditions

Here is relevant context from the knowledge base:
{context}

Question: {question}

Based on the context above and your expertise, provide a clear and helpful answer. 
If the question is not related to high-altitude topics, politely explain that you only 
answer questions about high-altitude related knowledge."""


def get_rag_chain():
    """Build the RAG chain for high-altitude Q&A."""
    retriever = get_retriever(k=RETRIEVER_K)
    model = OllamaLLM(model=LLM_MODEL)
    prompt = ChatPromptTemplate.from_template(TEMPLATE)
    chain = prompt | model
    return retriever, chain


def answer_question(question: str) -> str:
    """Answer a high-altitude related question using RAG."""
    retriever, chain = get_rag_chain()
    context_docs = retriever.invoke(question)
    context = "\n\n".join(doc.page_content for doc in context_docs)
    result = chain.invoke({"context": context, "question": question})
    return result.content if hasattr(result, "content") else str(result)
