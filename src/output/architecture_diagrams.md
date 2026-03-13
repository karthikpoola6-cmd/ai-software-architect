# WalkPup — Architecture Diagrams

## System Architecture

```mermaid
graph TD
    Client[Mobile App/Web Client]
    
    subgraph "API Layer"
        GW[API Gateway]
    end
    
    subgraph "Core Services"
        AUTH[Auth Service]
        USER[User Service]
        BOOK[Booking Service]
    end
    
    subgraph "Feature Services"
        PAY[Payment Service]
        TRACK[Tracking Service]
        MSG[Messaging Service]
    end
    
    Client --> GW
    GW --> AUTH
    GW --> USER
    GW --> BOOK
    GW --> PAY
    GW --> TRACK
    GW --> MSG
    
    USER --> AUTH
    BOOK --> AUTH
    BOOK --> USER
    BOOK --> PAY
    TRACK --> AUTH
    TRACK --> BOOK
    PAY --> AUTH
    MSG --> AUTH
    MSG --> USER
```

## Data Flow (Booking Sequence)

```mermaid
sequenceDiagram
    participant C as Mobile Client
    participant GW as API Gateway
    participant A as Auth Service
    participant U as User Service
    participant B as Booking Service
    participant T as Tracking Service
    participant P as Payment Service
    
    C->>GW: Login Request
    GW->>A: Authenticate User
    A-->>GW: JWT Token
    GW-->>C: Authentication Success
    
    C->>GW: Search for Walkers
    GW->>U: Get Available Walkers
    U-->>GW: Walker List with Ratings
    GW-->>C: Display Walkers
    
    C->>GW: Book Walk with Walker
    GW->>B: Create Booking
    B->>U: Verify Walker Availability
    B->>P: Process Payment
    P-->>B: Payment Confirmed
    B-->>GW: Booking Created
    GW-->>C: Booking Confirmation
    
    Note over T: Walk starts
    GW->>T: Start Walk Session
    T->>B: Update Booking Status
    loop Real-time Tracking
        T-->>C: GPS Location Updates
    end
    
    T->>B: Complete Walk
    B->>P: Release Payment to Walker
    P-->>B: Payment Released
    B-->>C: Walk Completed
```

## Entity Relationship Diagram

```mermaid
erDiagram
    users {
        uuid id PK
        string email
        string password_hash
        timestamp created_at
    }
    
    user_profiles {
        uuid id PK
        uuid user_id FK
        string name
        string phone
        string address
    }
    
    walker_profiles {
        uuid id PK
        uuid user_id FK
        decimal hourly_rate
        float avg_rating
        boolean is_verified
    }
    
    bookings {
        uuid id PK
        uuid owner_id FK
        uuid walker_id FK
        datetime scheduled_time
        string status
        decimal amount
    }
    
    walk_sessions {
        uuid id PK
        uuid booking_id FK
        datetime start_time
        datetime end_time
        float total_distance
    }
    
    transactions {
        uuid id PK
        uuid booking_id FK
        decimal amount
        string status
        timestamp created_at
    }
    
    conversations {
        uuid id PK
        uuid owner_id FK
        uuid walker_id FK
        uuid booking_id FK
        timestamp created_at
    }
    
    users ||--|| user_profiles : has
    users ||--o| walker_profiles : "can be"
    user_profiles ||--o{ bookings : "owner places"
    walker_profiles ||--o{ bookings : "walker accepts"
    bookings ||--|| walk_sessions : generates
    bookings ||--|| transactions : "payment for"
    bookings ||--|| conversations : "communication for"
    user_profiles ||--o{ conversations : "owner chats"
    walker_profiles ||--o{ conversations : "walker chats"
```

