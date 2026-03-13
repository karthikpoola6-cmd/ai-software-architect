"""Node 4: Generate API Contracts — creates OpenAPI 3.0 specs for each microservice."""

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage

from src.agent.state import AgentState
from src.prompts.apis_prompt import GENERATE_APIS_PROMPT
from src.utils.helpers import parse_json_response


llm = ChatAnthropic(model="claude-sonnet-4-20250514", max_tokens=16000)


def generate_apis(state: AgentState) -> dict:
    """Take microservices + schemas and return OpenAPI specs."""
    reqs = state["parsed_requirements"]

    services_str = "\n".join(
        "- {name}: {desc}\n  Endpoints: {eps}".format(
            name=svc["name"],
            desc=svc["description"],
            eps=", ".join(f"{ep['method']} {ep['path']}" for ep in svc["endpoints"]),
        )
        for svc in state["microservices"]
    )

    schemas_str = "\n".join(
        f"- {schema['service_name']}: tables = {', '.join(t['name'] for t in schema['tables'])}"
        for schema in state["database_schemas"]
    )

    prompt = GENERATE_APIS_PROMPT.format(
        app_name=reqs["app_name"],
        description=reqs["description"],
        services=services_str,
        schemas=schemas_str,
    )

    response = llm.invoke([HumanMessage(content=prompt)])
    parsed = parse_json_response(response.content)

    return {"api_contracts": parsed}
