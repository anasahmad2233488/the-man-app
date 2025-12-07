from agents.base import BaseAgent


class ResearchAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.research_topics = []