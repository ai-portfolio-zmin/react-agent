from src.tools.http_request import HTTPRequest
from functools import lru_cache
from src.config import RAG_URL
from src.tools.util import get_corpus


@lru_cache
def get_rag(url):
    return HTTPRequest(url)


def rag_answer(query: str):
    """
    answer user query
    :param query:
    :return:
    """
    corpus = get_corpus(query)
    rag = get_rag(RAG_URL)
    answer = rag.post(corpus=corpus, query=query)
    return answer


if __name__ == '__main__':
    print(rag_answer('fastapi', 'How do I define a request body with Pydantic models?'))
