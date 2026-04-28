```mermaid
graph TD
    subgraph "User Interface"
        UI[Web UI] --> |Displays| Dashboard
        UI --> |Manages| SectionUI[Sections]
        UI --> |Manages| ServerUI[Servers]
        UI --> |Monitors| TaskUI[Tasks]
        UI --> |Configures| SettingsUI[Settings]
    end
    
    subgraph "API Layer"
        API[API Endpoints] --> PanelAPI[Panel API]
        API --> SectionAPI[Section API]
        API --> ServerAPI[Server API]
        API --> TaskAPI[Task API]
    end
    
    subgraph "Core Infrastructure"
        Orchestration[Orchestration Engine] --> |Manages| Runtime[Runtime Engine]
        Orchestration --> |Uses| Config[Configuration System]
        Orchestration --> |Stores State| DB[Database]
        Runtime --> |Manages| Containers[Docker Containers]
        Config --> |Validates| Schema[JSON Schema]
        Config --> |Resolves| Settings[Effective Settings]
    end
    
    UI --> |Calls| API
    API --> |Uses| Orchestration
    
    class Dashboard,SectionUI,ServerUI,TaskUI,SettingsUI,PanelAPI,SectionAPI,ServerAPI,TaskAPI,Orchestration,Runtime,Config,DB,Containers,Schema,Settings highlight
```
