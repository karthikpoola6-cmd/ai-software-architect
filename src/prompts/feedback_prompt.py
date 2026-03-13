"""Prompt template for the Feedback Loop node."""

FEEDBACK_ROUTER_PROMPT = """You are a senior software architect assistant. The user has reviewed a generated software architecture and wants to make changes.

Current architecture state:
- App: {app_name}
- Services: {services}
- Tables: {tables}

User's feedback:
"{feedback}"

Determine which part of the pipeline needs to re-run based on the feedback. Choose ONE:

- "parse_requirements" — if the user wants to change the core idea, add/remove features, change user types, or modify constraints
- "decompose_services" — if the user wants to add/remove/merge microservices, change service boundaries, or modify endpoints
- "generate_schemas" — if the user wants to change database tables, columns, relationships, or data modeling
- "generate_apis" — if the user wants to change API contracts, endpoints, request/response formats
- "create_diagrams" — if the user only wants to change the visual diagrams

Also provide an updated user_input that incorporates the original idea PLUS the feedback, so downstream nodes produce the right output.

Return a JSON object:
{{
    "restart_from": "node_name",
    "updated_input": "the original idea with feedback incorporated into a single description"
}}

Return ONLY the JSON object, no other text."""
