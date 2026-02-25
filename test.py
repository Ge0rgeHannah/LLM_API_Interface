# NOTE: This script is not neccessary for implementation, it just for the testing of the module
from llm_interface import LLM
from pydantic import BaseModel

class TestStructure(BaseModel):
    response: str

#model = LLM('OpenAI', 'gpt-4o', temperature=0.7)
model = LLM('Gemma', 'gemma3:1b', temperature=0.7)

prompt = [{"role": "user", "content": "how can I solve 8x + 7 = -23"}]

#print(model.__dict__.items())

print(model.prompt(prompt, TestStructure).response)
