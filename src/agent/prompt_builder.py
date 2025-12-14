from google.genai import types


def build_text_content(text):
    text_part = types.Part.from_text(text=text)
    text_content = types.Content(role='user',
                                 parts=[text_part])
    return text_content


def build_function_response_content(function_name, result):
    functional_response_part = types.Part.from_function_response(name=function_name,
                                                                 response={'result': result})
    function_response_content = types.Content(role='user',
                                              parts=[functional_response_part])
    return function_response_content
