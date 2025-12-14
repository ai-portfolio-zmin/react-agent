from src.tools.calculator import calculate
from src.tools.external_info import get_bitcoin_price
from src.tools.rag_query import rag_answer
from src.tools.hybrid_search import search_docs
from typing import Callable

tool_list:list[Callable] = [calculate,
                            get_bitcoin_price,
                            rag_answer,
                            search_docs]


REGISTRY = {f.__name__ :f for f in tool_list}
