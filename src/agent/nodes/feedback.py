"""Node 6: Feedback Loop — analyzes user feedback and determines which node to re-run."""

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage

from src.agent.state import AgentState
from src.prompts.feedback_prompt import FEEDBACK_ROUTER_PROMPT
from src.utils.helpers import parse_json_response


llm = ChatAnthropic(model="claude-sonnet-4-20250514")


def process_feedback(state: AgentState) -> dict:
    """Analyze feedback and determine where to restart the pipeline."""
    reqs = state["parsed_requirements"]

    services_list = ", ".join(svc["name"] for svc in state["microservices"])
    tables_list = ", ".join(
        t["name"]
        for schema in state["database_schemas"]
        for t in schema["tables"]
    )

    prompt = FEEDBACK_ROUTER_PROMPT.format(
        app_name=reqs["app_name"],
        services=services_list,
        tables=tables_list,
        feedback=state["feedback"],
    )

    response = llm.invoke([HumanMessage(content=prompt)])
    parsed = parse_json_response(response.content)

    return {
        "restart_from": parsed["restart_from"],
        "user_input": parsed["updated_input"],
    }
