"""Prompt template for the Database Schema Generator node."""

GENERATE_SCHEMAS_PROMPT = """You are a senior database architect. Given the following microservices for an application, design the database schema for each service.

Application: {app_name}
Description: {description}

Microservices:
{services}

Return a JSON array where each element represents one service's database schema:
[
    {{
        "service_name": "Service Name",
        "tables": [
            {{
                "name": "table_name",
                "columns": [
                    {{"name": "id", "type": "UUID", "constraints": "PRIMARY KEY"}},
                    {{"name": "email", "type": "VARCHAR(255)", "constraints": "UNIQUE NOT NULL"}},
                    {{"name": "created_at", "type": "TIMESTAMP", "constraints": "DEFAULT NOW()"}}
                ],
                "description": "What this table stores"
            }}
        ]
    }}
]

Rules:
- Each service gets its own isolated database (microservice pattern)
- Every table must have an id (UUID) primary key and created_at/updated_at timestamps
- Use proper SQL types: UUID, VARCHAR, TEXT, INTEGER, BOOLEAN, TIMESTAMP, DECIMAL, JSONB
- Include foreign key references where tables relate to each other within the same service
- Use snake_case for all table and column names
- Design 2-4 tables per service as appropriate
- Return ONLY the JSON array, no other text"""
