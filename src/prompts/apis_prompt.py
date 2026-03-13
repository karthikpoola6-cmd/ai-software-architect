"""Prompt template for the API Contract Generator node."""

GENERATE_APIS_PROMPT = """You are a senior API architect. Given the following microservices and their database schemas, generate OpenAPI 3.0 specifications for each service.

Application: {app_name}
Description: {description}

Microservices and their endpoints:
{services}

Database schemas:
{schemas}

Return a single JSON object where each key is a service name and each value is a valid OpenAPI 3.0 specification object:
{{
    "Service Name": {{
        "openapi": "3.0.0",
        "info": {{
            "title": "Service Name API",
            "version": "1.0.0",
            "description": "What this API does"
        }},
        "paths": {{
            "/api/resource": {{
                "get": {{
                    "summary": "What this endpoint does",
                    "parameters": [...],
                    "responses": {{
                        "200": {{
                            "description": "Success response",
                            "content": {{
                                "application/json": {{
                                    "schema": {{
                                        "type": "object",
                                        "properties": {{...}}
                                    }}
                                }}
                            }}
                        }}
                    }}
                }}
            }}
        }}
    }}
}}

Rules:
- Generate specs for each service (skip API Gateway)
- Include request bodies for POST/PUT endpoints with proper schemas
- Include response schemas that match the database tables
- Add path parameters where needed (e.g., {{id}})
- Include 200, 201, 400, 401, and 404 response codes as appropriate
- Use $ref for reusable schemas where it makes sense
- Keep it concise — focus on the 2-3 most important endpoints per service
- Return ONLY the JSON object, no other text"""
