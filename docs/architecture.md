# Smart Travel Recommendation System – Architecture Diagram

```mermaid
flowchart TD
    USER[User / Browser]

    subgraph FRONTEND[Frontend Layer]
        HTML[HTML Templates]
        CSS[CSS]
        JS[JavaScript]
        MAP[Interactive World Map]
    end

    subgraph BACKEND[Backend Layer - Flask]
        ROUTES[Flask Routes]
        AUTH[Authentication]
        PREF[Travel Preferences]
        REC[Recommendation System]
    end

    subgraph DATABASE[Database Layer - PostgreSQL]
        USERS[(Users)]
        DEST[(Destinations)]
        PREFDB[(Travel Preferences)]
        FEEDBACK[(Destination Feedback)]
        RECS[(Recommendations)]
        IMAGES[(Destination Images)]
    end

    subgraph ML[Machine Learning Layer]
        DATA[Pandas Data Processing]
        MODEL[Random Forest Model]
        PRED[Prediction / Ranking]
    end

    USER --> FRONTEND
    FRONTEND --> ROUTES
    ROUTES --> AUTH
    ROUTES --> PREF
    ROUTES --> REC

    AUTH --> USERS
    PREF --> PREFDB
    REC --> DEST
    REC --> RECS
    REC --> FEEDBACK
    DEST --> IMAGES

    PREF --> DATA
    DATA --> MODEL
    MODEL --> PRED
    PRED --> RECS
    RECS --> ROUTES
    ROUTES --> FRONTEND