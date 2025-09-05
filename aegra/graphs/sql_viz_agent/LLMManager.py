from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import OllamaLLM
import json
import os

class LLMManager:
    def __init__(self):
        #self.llm = ChatOpenAI(model="gpt-4o", temperature=0)
        self.endpoint_url = os.getenv("OLLAMA_ENDPOINT_URL")
        self.llm = OllamaLLM(
            model="gpt-oss:20b",
            # temperature=0.7,
            # num_predict=256,
            base_url=self.endpoint_url,
            # # other params...
        )
    def invoke(self, prompt: ChatPromptTemplate, **kwargs) -> str:
        messages = prompt.format_messages(**kwargs)
        response = self.llm.invoke(messages)
        print("--- LLMManager.invoke called ---")
        print("\t\tLLM Response:", response)
        return response
        # try:
        #     parsed_response = json.loads(response)
        #     print(parsed_response)
        #     return {"response": parsed_response}
        # except json.JSONDecodeError:
        #     return {"error": "Failed to format data for visualization", "raw_response": response}
