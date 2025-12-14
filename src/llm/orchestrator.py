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
                 model: str):
        self.model = model
        self.client = genai.Client()

    def generate(self,
                 contents,
                 config):
        return self.client.models.generate_content(model=self.model,
                                                   contents=contents,
                                                   config=config
                                                   )
