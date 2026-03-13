# AI Software Architect Agent

An AI-powered agent that takes a product idea in plain English and generates a complete software architecture. It produces microservice decompositions, database schemas, API contracts, and architecture diagrams. Built with a conversational feedback loop so the user can refine the design iteratively.

## How It Works

1. The user describes an app idea in plain English (e.g., "I want to build Uber for dog walkers")
2. The agent parses the input and extracts structured requirements including user types, core features, and constraints
3. It decomposes the system into microservices, each with defined responsibilities, endpoints, and dependencies
4. For each service, it generates database schemas with tables, columns, types, and relationships
5. It produces OpenAPI 3.0 API contracts with request and response schemas for every endpoint
6. It generates three Mermaid architecture diagrams: system architecture, data flow sequence, and entity relationship
7. The user can provide feedback like "add a chat feature" or "remove the payment service" and the agent determines which pipeline stage to re-run, cascading changes through all downstream stages

The feedback loop uses Claude to analyze what the user wants to change and routes back to the correct pipeline node. Changes to services automatically regenerate schemas, APIs, and diagrams.

## Architecture

The pipeline is built with LangGraph, which chains six nodes together in a stateful graph with conditional routing for the feedback loop.

```
User Input (plain English)
      |
  Requirements Parser (Claude AI)
      |
  Service Decomposer (Claude AI)
      |
  Schema Generator (Claude AI)
      |
  API Contract Generator (Claude AI)
      |
  Diagram Generator (Claude AI)
      |
  Feedback Router (conditional)
      |
  "change X" --> routes back to relevant node
  "done"     --> outputs final architecture
```

Each node is a standalone module with its own prompt template. The graph passes a shared state object between nodes, where each node reads from upstream outputs and writes its own results. The feedback router uses Claude to determine which node to restart from, and all downstream nodes re-run automatically.

## Project Structure

```
src/
    agent/
        graph.py                  LangGraph pipeline with conditional feedback routing
        state.py                  Shared state schema (TypedDict) passed between all nodes
        nodes/
            parse_requirements.py     Extracts features, user types, and constraints from plain English
            decompose_services.py     Splits requirements into microservices with endpoints
            generate_schemas.py       Designs database tables and relationships per service
            generate_apis.py          Produces OpenAPI 3.0 specs per service
            create_diagrams.py        Generates Mermaid diagram code for three architecture views
            feedback.py               Analyzes user feedback and determines restart point

    prompts/
        requirements_prompt.py    Prompt template for requirements extraction
        decompose_prompt.py       Prompt template for service decomposition
        schemas_prompt.py         Prompt template for database schema generation
        apis_prompt.py            Prompt template for OpenAPI contract generation
        diagrams_prompt.py        Prompt template for Mermaid diagram generation
        feedback_prompt.py        Prompt template for feedback analysis and routing

    output/                       Generated architecture files (diagrams, JSON)
    utils/
        helpers.py                JSON parsing with markdown code fence stripping

tests/
    test_parse_requirements.py    End-to-end pipeline test with formatted output

run.py                            Interactive CLI with feedback loop
```

## Pipeline Output

Each run produces the following artifacts:

| Output | Format | Description |
|--------|--------|-------------|
| Parsed Requirements | JSON | App name, description, user types, features, constraints |
| Microservices | JSON | Service names, responsibilities, endpoints, dependencies |
| Database Schemas | JSON | Tables, columns, types, constraints per service |
| API Contracts | OpenAPI 3.0 JSON | Full endpoint specs with request/response schemas |
| Architecture Diagrams | Mermaid | System architecture, data flow sequence, ER diagram |

Diagrams are saved to `src/output/architecture_diagrams.md` and render natively on GitHub or in any Mermaid-compatible viewer.

## Tech Stack

| Component | Technology |
|-----------|-----------|
| AI | Claude API (Anthropic) |
| Agent Framework | LangGraph |
| LLM Integration | LangChain Anthropic |
| API Spec Format | OpenAPI 3.0 |
| Diagram Format | Mermaid |
| Output Formats | JSON, Markdown, YAML |
| Language | Python 3.13 |

## Setup

### Prerequisites

Get an Anthropic API key at console.anthropic.com.

### Installation

```
git clone https://github.com/karthikpoola6-cmd/ai-software-architect.git
cd ai-software-architect
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Configuration

Create a `.env` file with the following value.

```
ANTHROPIC_API_KEY=your_anthropic_api_key
```

## Usage

### Interactive Mode

Run the agent with the feedback loop. Describe your app, review the architecture, and refine it conversationally.

```
python3 run.py
```

### Test Mode

Run the full pipeline on a sample input and print all outputs.

```
python3 tests/test_parse_requirements.py
```

## Sample Output

```
============================================================
AI Software Architect Agent
============================================================

Describe your app idea:
> I want to build Uber for dog walkers

Running pipeline...

1. PARSED REQUIREMENTS
----------------------------------------
  App: PawWalk
  A marketplace app connecting dog owners with local dog walkers.
  Users: dog_owners, dog_walkers, admin
  Features: 9
    - User Registration & Profiles
    - Walker Discovery
    - Booking System
    - Real-time GPS Tracking
    - In-app Payments
    - Walker Availability Management
    - Rating & Review System
    - Push Notifications
    - Walk History & Reports

2. MICROSERVICES
----------------------------------------
  [API Gateway] — Routes requests and handles authentication
  [Auth Service] — User authentication and JWT management
  [User Service] — Profile management and walker discovery
  [Booking Service] — Walk scheduling and booking management
  [Tracking Service] — Real-time GPS tracking during walks
  [Payment Service] — Payment processing and billing
  [Review Service] — Ratings and reviews between users
  [Notification Service] — Push notifications and alerts

3. DATABASE SCHEMAS
----------------------------------------
  [Auth Service] — users, user_sessions
  [User Service] — user_profiles, walker_profiles, walker_availability, reviews
  [Booking Service] — bookings, booking_dogs, booking_status_history
  [Tracking Service] — walk_sessions, location_points, walk_events
  [Payment Service] — payment_methods, transactions
  [Review Service] — reviews, review_responses
  [Notification Service] — notifications, notification_preferences, device_tokens

4. API CONTRACTS
----------------------------------------
  [Auth Service]
    POST   /auth/register — Register a new user
    POST   /auth/login — Authenticate user login
    GET    /auth/validate — Validate authentication token

  [Booking Service]
    POST   /bookings — Create a new booking
    GET    /bookings/{userId} — Get user's bookings
    PUT    /bookings/{bookingId}/status — Update booking status

5. ARCHITECTURE DIAGRAMS
----------------------------------------
  [System Architecture] — generated
  [Data Flow (Booking Sequence)] — generated
  [Entity Relationship Diagram] — generated

  Diagrams saved to: src/output/architecture_diagrams.md

============================================================

Want to change anything? (type feedback or 'done' to finish):
> Add a real-time chat feature between owners and walkers

Processing feedback: "Add a real-time chat feature"
Re-generating affected sections...
```
