"""Interactive CLI — run the AI Software Architect Agent with feedback loop."""

import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dotenv import load_dotenv
load_dotenv()

from src.agent.graph import app


def display_requirements(reqs):
    """Display parsed requirements section."""
    print("\n1. PARSED REQUIREMENTS")
    print("-" * 40)
    print(f"  App: {reqs['app_name']}")
    print(f"  {reqs['description']}")
    print(f"  Users: {', '.join(reqs['user_types'])}")
    print(f"  Features: {len(reqs['core_features'])}")
    for f in reqs["core_features"]:
        print(f"    - {f['name']}")


def display_microservices(microservices):
    """Display microservices section."""
    print("\n2. MICROSERVICES")
    print("-" * 40)
    for svc in microservices:
        print(f"  [{svc['name']}] — {svc['description']}")
        for ep in svc["endpoints"]:
            print(f"    {ep['method']:6s} {ep['path']}")


def display_database_schemas(database_schemas):
    """Display database schemas section."""
    print("\n3. DATABASE SCHEMAS")
    print("-" * 40)
    for schema in database_schemas:
        tables = ", ".join(t["name"] for t in schema["tables"])
        print(f"  [{schema['service_name']}] — {tables}")


def display_api_contracts(api_contracts):
    """Display API contracts section."""
    print("\n4. API CONTRACTS")
    print("-" * 40)
    for service_name, spec in api_contracts.items():
        print(f"  [{service_name}]")
        for path, methods in spec.get("paths", {}).items():
            for method, details in methods.items():
                print(f"    {method.upper():6s} {path} — {details.get('summary', '')}")


def save_diagrams(reqs, diagrams):
    """Save architecture diagrams to file."""
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "output")
    os.makedirs(output_dir, exist_ok=True)

    diagram_labels = {
        "system_architecture": "System Architecture",
        "data_flow": "Data Flow (Booking Sequence)",
        "entity_relationship": "Entity Relationship Diagram",
    }

    md_content = f"# {reqs['app_name']} — Architecture Diagrams\n\n"

    for key, label in diagram_labels.items():
        diagram_code = diagrams.get(key, "")
        print(f"  [{label}] — generated")
        md_content += f"## {label}\n\n```mermaid\n{diagram_code}\n```\n\n"

    diagrams_path = os.path.join(output_dir, "architecture_diagrams.md")
    with open(diagrams_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    print("\n  Diagrams saved to: src/output/architecture_diagrams.md")


def save_json_output(result):
    """Save full output as JSON."""
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "output")
    json_path = os.path.join(output_dir, "architecture_output.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    print("  Full output saved to: src/output/architecture_output.json")


def display_results(result):
    """Display the full architecture output."""
    reqs = result["parsed_requirements"]
    
    display_requirements(reqs)
    display_microservices(result["microservices"])
    display_database_schemas(result["database_schemas"])
    display_api_contracts(result["api_contracts"])
    
    # Diagrams
    print("\n5. ARCHITECTURE DIAGRAMS")
    print("-" * 40)
    
    save_diagrams(reqs, result["architecture_diagrams"])
    save_json_output(result)


def main():
    print("=" * 60)
    print("  AI Software Architect Agent")
    print("  Describe your app idea and get a full architecture.")
    print("=" * 60)

    user_input = input("\nDescribe your app idea:\n> ").strip()
    if not user_input:
        print("No input provided. Exiting.")
        return

    print("\nGenerating architecture (this takes a minute)...\n")
    result = app.invoke({"user_input": user_input})
    display_results(result)

    # Feedback loop
    while True:
        print("\n" + "=" * 60)
        feedback = input("\nWant to change anything? (type feedback or 'done' to finish):\n> ").strip()

        if not feedback or feedback.lower() in ("done", "exit", "quit", "no", "n"):
            print("\nArchitecture finalized! Check src/output/ for all files.")
            break

        print(f"\nProcessing feedback: \"{feedback}\"")
        print("Re-generating affected sections...\n")

        # Run feedback through the process_feedback node, then cascade
        result["feedback"] = feedback
        result["restart_from"] = None
        result = app.invoke(result)

        # Clear feedback for next iteration
        result["feedback"] = None
        result["restart_from"] = None
        display_results(result)


if __name__ == "__main__":
    main()