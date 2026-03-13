"""Prompt template for the Architecture Diagram Generator node."""

GENERATE_DIAGRAMS_PROMPT = """You are a senior software architect. Given the following microservices architecture, generate Mermaid diagram code for three different architecture views.

Application: {app_name}
Description: {description}

Microservices:
{services}

Database tables per service:
{schemas}

Generate a JSON object with exactly three keys, each containing valid Mermaid diagram code as a string:

{{
    "system_architecture": "graph TD\\n  ...",
    "data_flow": "sequenceDiagram\\n  ...",
    "entity_relationship": "erDiagram\\n  ..."
}}

Diagram requirements:

1. **system_architecture** (graph TD): Show all microservices as nodes, the API Gateway at the top, arrows showing which services depend on which. Include a Client/Mobile App node at the very top connecting to the Gateway. Use subgraphs to group related services.

2. **data_flow** (sequenceDiagram): Show the flow for a typical booking — from the user opening the app, discovering a walker, booking a walk, tracking in real time, and paying. Include the key services involved as participants.

3. **entity_relationship** (erDiagram): Show the main database entities across all services and their relationships. Include key fields (id, name/title, and 1-2 important fields per entity). Use proper ER notation (||--o{{, }}o--||, etc.).

Rules:
- Use valid Mermaid syntax only
- Use \\n for newlines within each diagram string
- Keep diagrams readable — not too many nodes/connections
- Use descriptive labels on arrows/connections
- Return ONLY the JSON object, no other text"""
