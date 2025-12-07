from langchain_openai import ChatOpenAI
from typing import List, Dict, Any

class OpenAIModel(ChatOpenAI):
    history: List[Dict[str, Any]] = []

    def __init__(self, model_name, api_key, **kwargs):
        super().__init__(
            model=model_name,
            api_key=api_key,
            **kwargs
        )

    def invoke(self, prompt):
        self.history.append({
            "type": "user",
            "content": prompt
        })
        response = super().invoke(self.history)
        self.history.append(response)
        return response