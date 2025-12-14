from google import genai
from dotenv import load_dotenv
import logging

logger = logging.getLogger('Agent')
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter(
    "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
))
logger.addHandler(handler)

load_dotenv()

class Orchestrator:

    def __init__(self,
                 api_key: str,
                 model: str):
        self.model = model
        self.client = genai.Client(api_key=api_key)

    def generate(self,
                 contents,
                 config):
        return self.client.models.generate_content(model=self.model,
                                                   contents=contents,
                                                   config=config
                                                   )
