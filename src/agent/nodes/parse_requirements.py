"""Node 1: Parse Requirements — takes plain English and extracts structured requirements."""

try:
    from langchain_anthropic import ChatAnthropic
except ImportError:
    ChatAnthropic = None

try:
    from langchain_core.messages import HumanMessage
except ImportError:
    HumanMessage = None

from src.agent.state import AgentState
from src.prompts.requirements_prompt import REQUIREMENTS_PARSER_PROMPT
from src.utils.helpers import parse_json_response


llm = ChatAnthropic(model="claude-sonnet-4-20250514") if ChatAnthropic else None


def parse_requirements(state: AgentState) -> dict:
    """Take user input and return parsed requirements using Claude."""
    if not llm or not HumanMessage:
        raise ImportError("Required langchain dependencies are not installed")
    
    prompt = REQUIREMENTS_PARSER_PROMPT.format(user_input=state["user_input"])
    response = llm.invoke([HumanMessage(content=prompt)])
    parsed = parse_json_response(response.content)

    return {"parsed_requirements": parsed}