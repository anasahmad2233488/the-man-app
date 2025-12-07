import importlib
import settings

class BaseAgent:
    def __init__(self):
        self.initialize_agent()
        self.assistant = None
        self.tools = []
    
    def initialize_agent(self):
        model_type = settings.model_type
        module = importlib.import_module(f"integrations.models.{model_type.lower()}")
        Model = getattr(module, f"{model_type}Model")
        self.assistant = Model(
            api_key=settings.model_api_key,
            model_name=settings.model_name,
            tools=self.tools
            )
    
    def invoke(self, prompt: str) -> str:
        """Invoke the agent with the given prompt and return the response."""
        raise NotImplementedError("Subclasses must implement this method.")
    
    