

amzn_key_words = ['amzn','amazon','price','product','review','buy','keyboard','mouse','game']
fast_api_key_words = ['fastapi','pydantic','request body','endpoint','route','schema','api']

def get_corpus(query):
    if any([k in query.lower() for k in amzn_key_words]):
        return 'amzn'
    elif any([k in query.lower() for k in fast_api_key_words]):
        return 'fastapi'
    else:
        return 'fastapi'
