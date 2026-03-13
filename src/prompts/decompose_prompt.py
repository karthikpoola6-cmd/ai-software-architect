"""Prompt template for the Microservice Decomposition node."""

DECOMPOSE_SERVICES_PROMPT = """You are a senior software architect. Given the following parsed requirements for an application, decompose the system into microservices.

Application: {app_name}
Description: {description}
User Types: {user_types}
Core Features:
{features}
Constraints: {constraints}

Return a JSON array of microservices with exactly this structure:
[
    {{
        "name": "Service Name",
        "description": "What this service handles",
        "responsibilities": ["responsibility 1", "responsibility 2"],
        "endpoints": [
            {{"method": "GET", "path": "/api/resource", "description": "What this endpoint does"}},
            {{"method": "POST", "path": "/api/resource", "description": "What this endpoint does"}}
        ],
        "dependencies": ["Other Service Name"]
    }}
]

Rules:
- Create 4-8 microservices appropriate for the app's complexity
- Always include an Auth/Identity service and an API Gateway
- Each service should have 2-5 key REST endpoints
- List dependencies as names of other services this one communicates with
- Follow single-responsibility principle — each service owns one domain
- Return ONLY the JSON array, no other text"""
