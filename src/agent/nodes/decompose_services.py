"""Node 2: Decompose Services — splits parsed requirements into microservices."""

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage

from src.agent.state import AgentState
from src.prompts.decompose_prompt import DECOMPOSE_SERVICES_PROMPT
from src.utils.helpers import parse_json_response


llm = ChatAnthropic(model="claude-sonnet-4-20250514")


def decompose_services(state: AgentState) -> dict:
    """Take parsed requirements and return a list of microservices."""
    reqs = state["parsed_requirements"]

    features_str = "\n".join(
        f"- {f['name']}: {f['description']}" for f in reqs["core_features"]
    )

    prompt = DECOMPOSE_SERVICES_PROMPT.format(
        app_name=reqs["app_name"],
        description=reqs["description"],
        user_types=", ".join(reqs["user_types"]),
        features=features_str,
        constraints=", ".join(reqs["constraints"]),
    )

    response = llm.invoke([HumanMessage(content=prompt)])
    parsed = parse_json_response(response.content)

    return {"microservices": parsed}
