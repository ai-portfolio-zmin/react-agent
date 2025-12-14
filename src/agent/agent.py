from src.agent.system_prompt import SYSTEMPROMPT
from src.agent.prompt_builder import build_text_content, build_function_response_content
from src.tools.calculator import calculate
from src.tools.external_info import get_bitcoin_price
from src.tools.registry import REGISTRY, tool_list
from src.llm.orchestrator import Orchestrator
from google.genai import types

import logging

logger = logging.getLogger('agent')
handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter(
    "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
))
logger.setLevel(logging.INFO)
logger.addHandler(handler)


class Agent:

    def __init__(self,
                 system_prompt: str,
                 orchestrator: Orchestrator):
        self.system_prompt = system_prompt
        self.orchestrator = orchestrator

    def run(self,
            query: str,
            tools: list = None,
            ):
        logger.info(f'user query: {query}')
        user_contents = build_text_content(f'{self.system_prompt}\n\nQuestion: {query}')
        contents = [user_contents]
        if tools is not None:
            config = types.GenerateContentConfig(tools=tools, automatic_function_calling={"disable": True})
        else:
            config = types.GenerateContentConfig()
        resp = self.orchestrator.generate(contents, config=config)
        logger.info(f'Gemini: {resp.candidates[0].content}')
        steps = []
        loop_count = 1
        while resp.candidates[0].content.parts[0].function_call is not None:
            logger.info(f'Loop: {loop_count}')
            content = resp.candidates[0].content
            function_call = content.parts[0].function_call
            contents.append(content)
            function_name = function_call.name
            kwargs = function_call.args

            if function_name in REGISTRY:
                logger.info(f'calling {function_name}({kwargs})')
                result = REGISTRY.get(function_name)(**kwargs)
                logger.info(f'result: {result}')
            else:
                logger.error(f'{function_name} not defined in REGISTRY')
                raise ValueError(f'{function_name} not defined in REGISTRY')
            step = {'tool_name': function_name,
                    'args': kwargs,
                    'result': result}
            steps.append(step)
            response = build_function_response_content(function_name, result)
            contents.append(response)
            resp = self.orchestrator.generate(contents, config=config)
            logger.info(f'Gemini: {resp.candidates[0].content}')
            loop_count += 1
        return {'answer': resp.text,
                'steps': steps,
                'history': [content.model_dump() for content in contents]}


if __name__ == '__main__':
    import os
    from src.config import GEMINI_MODEL

    ochestrator = Orchestrator(os.getenv('GEMINI_API_KEY'),
                               GEMINI_MODEL)
    agent = Agent(SYSTEMPROMPT, ochestrator)
    result = agent.run('btc price * 0.1?', tools=tool_list)


