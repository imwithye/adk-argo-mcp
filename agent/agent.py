import os
from google.adk.agents.llm_agent import LlmAgent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters
from dotenv import load_dotenv

load_dotenv()
env = os.environ

root_agent = LlmAgent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    tools=[
        MCPToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="npx",
                    args=[
                        "-y",
                        "argocd-mcp@latest",
                        "stdio"
                    ],
                    env={
                        "ARGOCD_BASE_URL": env.get("ARGOCD_BASE_URL"),
                        "ARGOCD_API_TOKEN": env.get("ARGOCD_API_TOKEN"),
                        # Add this if you are using self-signed certificates
                        "NODE_TLS_REJECT_UNAUTHORIZED": "0",
                    }
                )
            )
        ),
    ]
)
