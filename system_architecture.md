
# CogniStream System Architecture

## Architecture Flow

Developer
    |
    v
Frontend Dashboard
(HTML, CSS, JavaScript)
    |
    v
FastAPI Backend
    |
    +-------------------+
    |                   |
    v                   v
JSON Storage       Analytics Service
    |                   |
    v                   v
Events, Commits,   Pandas and Polars
Messages               |
                       v
                 Productivity Results
                       |
                       v
                 Dashboard Charts

## Reporting Flow

FastAPI Backend
       |
       v
Export Service
       |
       +-------- CSV
       |
       +-------- PDF
