"""Demo script — run the full pipeline on a sample input."""

import json
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
load_dotenv()

from src.agent.graph import app


def print_microservices(microservices):
    """Print microservices information."""
    print("\n2. MICROSERVICES")
    print("-" * 40)
    for svc in microservices:
        print(f"\n  [{svc['name']}]")
        print(f"  {svc['description']}")
        print(f"  Endpoints:")
        for ep in svc["endpoints"]:
            print(f"    {ep['method']:6s} {ep['path']} — {ep['description']}")
        if svc["dependencies"]:
            print(f"  Depends on: {', '.join(svc['dependencies'])}")


def print_database_schemas(database_schemas):
    """Print database schemas information."""
    print("\n3. DATABASE SCHEMAS")
    print("-" * 40)
    for schema in database_schemas:
        print(f"\n  [{schema['service_name']}]")
        for table in schema["tables"]:
            print(f"\n    Table: {table['name']} — {table['description']}")
            for col in table["columns"]:
                print(f"      {col['name']:25s} {col['type']:20s} {col['constraints']}")


def print_api_contracts(api_contracts):
    """Print API contracts information."""
    print("\n4. API CONTRACTS (OpenAPI 3.0)")
    print("-" * 40)
    for service_name, spec in api_contracts.items():
        print(f"\n  [{service_name}] — {spec.get('info', {}).get('description', '')}")
        for path, methods in spec.get("paths", {}).items():
            for method, details in methods.items():
                print(f"    {method.upper():6s} {path}")
                print(f"           {details.get('summary', '')}")


def save_architecture_diagrams(result, reqs, output_dir):
    """Save architecture diagrams to markdown file."""
    print("\n5. ARCHITECTURE DIAGRAMS (Mermaid)")
    print("-" * 40)

    diagram_labels = {
        "system_architecture": "System Architecture",
        "data_flow": "Data Flow (Booking Sequence)",
        "entity_relationship": "Entity Relationship Diagram",
    }

    diagrams = result["architecture_diagrams"]
    md_content = f"# {reqs['app_name']} — Architecture Diagrams\n\n"

    for key, label in diagram_labels.items():
        diagram_code = diagrams.get(key, "")
        print(f"\n  [{label}]")
        preview = diagram_code[:100].replace("\n", " ")
        print(f"  {preview}...")
        md_content += f"## {label}\n\n```mermaid\n{diagram_code}\n```\n\n"

    diagrams_path = os.path.join(output_dir, "architecture_diagrams.md")
    with open(diagrams_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"\n  Diagrams saved to: {diagrams_path}")
    print("  Open in VS Code or GitHub to see rendered diagrams!")


def main():
    sample_input = "I want to build Uber for dog walkers. Dog owners can find nearby walkers, book walks, track their dog in real time, and pay through the app. Walkers can set their availability and rates."

    print("=" * 60)
    print("AI Software Architect Agent")
    print("=" * 60)
    print(f"\nInput: {sample_input}\n")

    print("Running pipeline...\n")
    result = app.invoke({"user_input": sample_input})
    reqs = result["parsed_requirements"]

    # Node 1 output
    print("1. PARSED REQUIREMENTS")
    print("-" * 40)
    print(json.dumps(reqs, indent=2))

    # Node 2-4 output
    print_microservices(result["microservices"])
    print_database_schemas(result["database_schemas"])
    print_api_contracts(result["api_contracts"])

    # Node 5 output — save Mermaid diagrams to markdown file
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src", "output")
    os.makedirs(output_dir, exist_ok=True)
    save_architecture_diagrams(result, reqs, output_dir)


if __name__ == "__main__":
    main()