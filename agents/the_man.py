from agents.base import BaseAgent
from langchain_mcp_adapters.client import MultiServerMCPClient  

# windows mcp adapters in mcps folder
the_man_mcps = {
    "windows": {
        "transport": "stdio",
        "command": "python",
        "args": ["integrations/mcps/windows.py"],
    }
}
    

class TheManAgent(BaseAgent):
    def __init__(self):
        self.mcps = []
        self.subagents = []
        self.vector_store = None

        self.intialize_mcps()
        super().__init__()

    def intialize_mcps(self):
        for mcp_name, config in the_man_mcps.items():
            mcp_client = MultiServerMCPClient(
                transport=config["transport"],
                command=config["command"],
                args=config["args"]
            )
            self.mcps.append(mcp_client)
            tools = mcp_client.get_tool_names()
            self.tools.extend(tools)
        
    def tool_names(self) -> list[str]:
        return ["greet", "farewell"]

    def tool_call(self, tool_name: str, *args, **kwargs):
        if tool_name == "greet":
            return self.greet(*args, **kwargs)
        elif tool_name == "farewell":
            return self.farewell(*args, **kwargs)
        else:
            raise ValueError(f"Unknown tool: {tool_name}")

    def process_input(self, input_data: str) -> str:
        if "hello" in input_data.lower():
            return self.tool_call("greet")
        elif "bye" in input_data.lower():
            return self.tool_call("farewell")
        else:
            return "I don't understand."

    def get_state(self) -> dict:
        return {"state": "idle"}

    def set_state(self, state: dict):
        pass  # No state

    def invoke(self, prompt: str) -> str:
        response = self.agent.invoke(prompt)
        
        # check if any mcp tool needs to be called
        tool_responses = []
        for mcp in self.mcps:
            if mcp.can_handle_response(response):
                tool_response = mcp.call_tool_from_response(response)
                tool_responses.append(tool_response)
            return self.invoke(tool_response)
        return response.content
