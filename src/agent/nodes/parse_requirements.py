"""Node 1: Parse Requirements — takes plain English and extracts structured requirements."""

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage

from src.agent.state import AgentState
from src.prompts.requirements_prompt import REQUIREMENTS_PARSER_PROMPT
from src.utils.helpers import parse_json_response


llm = ChatAnthropic(model="claude-sonnet-4-20250514")


def parse_requirements(state: AgentState) -> dict:
    """Take user input and return parsed requirements using Claude."""
    prompt = REQUIREMENTS_PARSER_PROMPT.format(user_input=state["user_input"])
    response = llm.invoke([HumanMessage(content=prompt)])
    parsed = parse_json_response(response.content)

    return {"parsed_requirements": parsed}
