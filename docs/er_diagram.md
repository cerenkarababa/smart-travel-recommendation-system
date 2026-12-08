# Smart Travel Recommendation System – ER Diagram

```mermaid
erDiagram
    USERS ||--o| AUTH_ACCOUNTS : has
    USERS ||--o{ TRAVEL_PREFERENCES : defines
    USERS ||--o{ DESTINATION_FEEDBACK : gives
    USERS o|--o{ RECOMMENDATIONS : receives
    DESTINATIONS ||--o{ DESTINATION_FEEDBACK : receives
    DESTINATIONS ||--o{ RECOMMENDATIONS : appears_in
    DESTINATIONS ||--o{ DESTINATION_IMAGES : has