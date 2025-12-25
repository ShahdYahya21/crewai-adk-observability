from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm

root_agent = LlmAgent(
    name="root_agent",
    model=LiteLlm(model="openai/gpt-4o-mini"),
    instruction="You are a helpful assistant."
)
