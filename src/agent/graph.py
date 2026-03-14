"""Main LangGraph agent graph — wires up all the nodes in the pipeline."""

try:
    from langgraph.graph import StateGraph, START, END
except ImportError:
    # Fallback or mock implementation
    class StateGraph:
        def __init__(self, state_class):
            pass
        def add_node(self, name, func):
            pass
        def add_conditional_edges(self, start, route_func, routes):
            pass
        def add_edge(self, from_node, to_node):
            pass
        def compile(self):
            return self
    
    START = "START"
    END = "END"

from src.agent.state import AgentState
from src.agent.nodes.parse_requirements import parse_requirements
from src.agent.nodes.decompose_services import decompose_services
from src.agent.nodes.generate_schemas import generate_schemas
from src.agent.nodes.generate_apis import generate_apis
from src.agent.nodes.create_diagrams import create_diagrams
from src.agent.nodes.feedback import process_feedback


def route_entry(state: AgentState) -> str:
    """Route to feedback processing if feedback exists, otherwise start fresh."""
    if state.get("feedback"):
        return "process_feedback"
    return "parse_requirements"


def route_after_feedback(state: AgentState) -> str:
    """Route to the correct node based on feedback analysis."""
    return state.get("restart_from", "parse_requirements")


def build_graph():
    """Build and compile the agent graph with feedback loop."""
    graph = StateGraph(AgentState)

    # Add all nodes
    graph.add_node("parse_requirements", parse_requirements)
    graph.add_node("decompose_services", decompose_services)
    graph.add_node("generate_schemas", generate_schemas)
    graph.add_node("generate_apis", generate_apis)
    graph.add_node("create_diagrams", create_diagrams)
    graph.add_node("process_feedback", process_feedback)

    # Entry point: route based on whether feedback exists
    graph.add_conditional_edges(
        START,
        route_entry,
        {
            "parse_requirements": "parse_requirements",
            "process_feedback": "process_feedback",
        },
    )

    # Linear pipeline edges
    graph.add_edge("parse_requirements", "decompose_services")
    graph.add_edge("decompose_services", "generate_schemas")
    graph.add_edge("generate_schemas", "generate_apis")
    graph.add_edge("generate_apis", "create_diagrams")
    graph.add_edge("create_diagrams", END)

    # Feedback routes back to the appropriate node
    graph.add_conditional_edges(
        "process_feedback",
        route_after_feedback,
        {
            "parse_requirements": "parse_requirements",
            "decompose_services": "decompose_services",
            "generate_schemas": "generate_schemas",
            "generate_apis": "generate_apis",
            "create_diagrams": "create_diagrams",
        },
    )

    return graph.compile()


# Pre-built compiled graph ready to use
app = build_graph()