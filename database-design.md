# Database and ORM design draft

## Scope

The system records campus clubs, memberships, events, registrations, inventory and announcements. A user can belong to multiple clubs and register for multiple events. Each event belongs to one club.

## ERD

```mermaid
erDiagram
    USER ||--o{ CLUB_MEMBER : joins
    CLUB ||--o{ CLUB_MEMBER : contains
    CLUB ||--o{ EVENT : organizes
    EVENT ||--o{ EVENT_REGISTRATION : receives
    USER ||--o{ EVENT_REGISTRATION : submits
    CLUB ||--o{ INVENTORY : owns
    CLUB ||--o{ ANNOUNCEMENT : publishes
    USER {
        bigint id PK
        string username UK
        string role
    }
    CLUB {
        bigint id PK
        string name UK
        text description
        datetime created_at
    }
    CLUB_MEMBER {
        bigint id PK
        bigint club_id FK
        bigint user_id FK
        string position
        date joined_at
    }
    EVENT {
        bigint id PK
        bigint club_id FK
        string title
        text description
        string location
        datetime starts_at
        int capacity
        string status
    }
    EVENT_REGISTRATION {
        bigint id PK
        bigint event_id FK
        bigint user_id FK
        string status
        datetime registered_at
    }
    INVENTORY {
        bigint id PK
        bigint club_id FK
        string name
        int quantity
        text notes
    }
    ANNOUNCEMENT {
        bigint id PK
        bigint club_id FK
        string title
        text body
        datetime published_at
    }
```

The diagram covers business entities. User inherits Django AbstractUser fields. Django also creates framework tables for permissions, groups, sessions and migrations.

## Data dictionary

All business models have an automatically generated bigint primary key id. Foreign keys reference the corresponding id. All listed foreign keys are required and use Django CASCADE deletion.

| Model | Fields besides id |
|---|---|
| User | username (unique, inherited), role (varchar 10, admin/leader/student, default student); inherited AbstractUser fields include password, email, first_name, last_name, is_active, is_staff, is_superuser, last_login and date_joined, plus Django group and permission relations |
| Club | name (varchar 150, unique), description (text, may be blank), created_at (datetime, automatic) |
| ClubMember | club_id (FK), user_id (FK), position (varchar 10, member/leader, default member), joined_at (date, automatic); unique club_id + user_id |
| Event | club_id (FK), title (varchar 180), description (text, may be blank), location (varchar 180), starts_at (datetime), capacity (integer >= 1), status (varchar 12, draft/open/closed/completed, default draft) |
| EventRegistration | event_id (FK), user_id (FK), status (varchar 12, registered/cancelled, default registered), registered_at (datetime, automatic); unique event_id + user_id |
| Inventory | club_id (FK), name (varchar 150), quantity (nonnegative integer, default 0), notes (text, may be blank); unique club_id + name |
| Announcement | club_id (FK), title (varchar 180), body (text), published_at (datetime) |

## Normalization

Each field stores one value in its intended domain. Memberships and registrations use separate junction tables to represent many-to-many relationships. Their attributes describe the specific user-club or user-event pair. Club names and event details are stored once in their respective tables. This avoids repeating descriptive data in junction rows. Review functional dependencies against the final requirements before claiming 3NF in the report.

## ORM mapping and loading

ForeignKey represents each one-to-many relationship. ClubMember and EventRegistration explicitly represent the many-to-many associations and hold their own attributes. Django CASCADE deletes dependent records through its deletion collector. Review whether deleting clubs should be allowed when historical registrations exist. A soft-delete or PROTECT policy may be preferable for production retention.

Django evaluates querysets lazily. Accessing related objects separately in a loop can cause N+1 queries. For a registration list, use:

    rows = EventRegistration.objects.select_related("event__club", "user")

For clubs with multiple events, use:

    clubs = Club.objects.prefetch_related("events")

select_related uses joins for single-valued relations. prefetch_related fetches related collections separately and combines them in Python. Loading everything eagerly can increase memory use and unnecessary data transfer. Measure the actual page query count and latency with realistic data.

## Critical evaluation draft

Django ORM maps records to Python objects and tracks changes through explicit save operations. It does not automatically flush arbitrary in-memory changes. QuerySet.update() executes directly and bypasses model save() hooks. Transactions are needed when several writes must succeed together.

Compared with hand-written SQL or JDBC access, ORM queries reduce repetitive mapping code and make routine schema changes easier to maintain. They can hide expensive joins and produce N+1 queries when relationships are accessed repeatedly. Hand-written parameterized SQL can express specialized reporting queries directly, but requires manual mapping and more database-specific maintenance. The project uses ORM for relational access as required by the brief.

Migrations record schema evolution and support repeatable deployment. Review generated operations before applying them to shared databases, especially when adding required fields or changing existing data. Test migrations on a fresh database and on a copy of existing data. The team should add measured query counts and actual observations from its own implementation to this draft.

## Verification record

Run python manage.py test clubs to verify membership and registration uniqueness, club deletion behavior, inventory uniqueness and joined loading. The included joined-loading test checks one query for the tested access pattern. Record actual results and commit identifiers in the final report.
