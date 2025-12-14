from functools import lru_cache
from src.config import SEARCH_URL
from src.tools.http_request import HTTPRequest
from src.tools.util import get_corpus


@lru_cache
def get_hybrid_retriver(url):
    return HTTPRequest(url)


def search_docs(query: str,
                top_k: int =5):
    """
    given query, search top_k most relevant documents using mixed search (BM25 and embedding)
    :param query:
    :param top_k: top_k relevant documents to be returned
    :return:
    """
    corpus = get_corpus(query)
    hybrid_retriver = get_hybrid_retriver(SEARCH_URL)
    docs = hybrid_retriver.post(corpus=corpus, query=query, top_k=top_k)
    return docs


if __name__ == '__main__':

    answer = search_docs('amzn', 'gaming mouse')
    print(answer)
