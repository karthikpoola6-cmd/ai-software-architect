"""Node 3: Generate Database Schemas — designs DB tables for each microservice."""

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage

from src.agent.state import AgentState
from src.prompts.schemas_prompt import GENERATE_SCHEMAS_PROMPT
from src.utils.helpers import parse_json_response


llm = ChatAnthropic(model="claude-sonnet-4-20250514")


def generate_schemas(state: AgentState) -> dict:
    """Take microservices and return database schemas for each."""
    reqs = state["parsed_requirements"]

    services_str = "\n".join(
        f"- {svc['name']}: {svc['description']} (endpoints: {', '.join(ep['path'] for ep in svc['endpoints'])})"
        for svc in state["microservices"]
    )

    prompt = GENERATE_SCHEMAS_PROMPT.format(
        app_name=reqs["app_name"],
        description=reqs["description"],
        services=services_str,
    )

    response = llm.invoke([HumanMessage(content=prompt)])
    parsed = parse_json_response(response.content)

    return {"database_schemas": parsed}
