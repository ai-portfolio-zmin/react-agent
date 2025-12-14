import inspect
from typing import Callable

type_mapping = {'float': 'number',
                'int': 'integer',
                'str': 'string',
                'list': 'array'}


def build_tool_schema(f: Callable) -> dict:
    description = inspect.getdoc(f).strip().split('\n')[0]
    signiture = inspect.signature(f)

    required_fields = []
    fields = {}
    for name, param in signiture.parameters.items():
        if param.default is inspect._empty:
            required_fields.append(name)
        fields[name] = {'type':type_mapping.get(str(param.annotation.__name__),'str')}


    param_dict = {"type": 'object',
                  "properties": fields,
                  "required": required_fields
                  }
    return {
        "function_declarations": [{
            "name": f.__name__,
            "description": description,
            "parameters":param_dict
        }]
    }


