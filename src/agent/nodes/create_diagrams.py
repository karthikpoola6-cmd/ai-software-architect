"""Node 5: Create Architecture Diagrams — generates Mermaid diagrams for the architecture."""

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage

from src.agent.state import AgentState
from src.prompts.diagrams_prompt import GENERATE_DIAGRAMS_PROMPT
from src.utils.helpers import parse_json_response


llm = ChatAnthropic(model="claude-sonnet-4-20250514", max_tokens=4096)


def create_diagrams(state: AgentState) -> dict:
    """Take microservices + schemas and return Mermaid diagram code."""
    reqs = state["parsed_requirements"]

    services_str = "\n".join(
        "- {name}: {desc} (depends on: {deps})".format(
            name=svc["name"],
            desc=svc["description"],
            deps=", ".join(svc["dependencies"]) if svc["dependencies"] else "none",
        )
        for svc in state["microservices"]
    )

    schemas_str = "\n".join(
        "- {svc}: {tables}".format(
            svc=schema["service_name"],
            tables=", ".join(t["name"] for t in schema["tables"]),
        )
        for schema in state["database_schemas"]
    )

    prompt = GENERATE_DIAGRAMS_PROMPT.format(
        app_name=reqs["app_name"],
        description=reqs["description"],
        services=services_str,
        schemas=schemas_str,
    )

    response = llm.invoke([HumanMessage(content=prompt)])
    parsed = parse_json_response(response.content)

    return {"architecture_diagrams": parsed}
