"""Agent state schema — shared state that flows through the LangGraph pipeline."""

from typing import TypedDict


class RequirementFeature(TypedDict):
    name: str
    description: str


class ParsedRequirements(TypedDict):
    app_name: str
    description: str
    user_types: list[str]
    core_features: list[RequirementFeature]
    constraints: list[str]


class ServiceEndpoint(TypedDict):
    method: str
    path: str
    description: str


class Microservice(TypedDict):
    name: str
    description: str
    responsibilities: list[str]
    endpoints: list[ServiceEndpoint]
    dependencies: list[str]


class Column(TypedDict):
    name: str
    type: str
    constraints: str


class Table(TypedDict):
    name: str
    columns: list[Column]
    description: str


class ServiceSchema(TypedDict):
    service_name: str
    tables: list[Table]


class AgentState(TypedDict):
    """State that gets passed between all nodes in the graph."""
    user_input: str
    parsed_requirements: ParsedRequirements | None
    microservices: list[Microservice] | None
    database_schemas: list[ServiceSchema] | None
    api_contracts: dict | None
    architecture_diagrams: dict | None
    feedback: str | None
    restart_from: str | None
