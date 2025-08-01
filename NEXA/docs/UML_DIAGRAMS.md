# UML Diagrams

## Class Diagram
```plantuml
@startuml
class App {
}
class Layout {
}
class Dashboard {
}
App --> Layout
Layout --> Dashboard
@enduml
```

## Sequence Diagram
```plantuml
@startuml
actor User
User -> App: Open Dashboard
App -> Layout: Render Layout
Layout -> Dashboard: Render Dashboard
Dashboard -> "Backend Service": Fetch Status/API Call
"Backend Service" --> Dashboard: Return Data
Dashboard --> User: Display Results
@enduml
```

## Component Diagram
```plantuml
@startuml
package "Frontend" {
  [App]
  [Layout]
  [Dashboard]
}
package "Backend Services" {
  [Meeting Summarizer]
  [NFR Platform]
  [Payload Generator]
  [Search Retrieval]
}
[App] --> [Layout]
[Layout] --> [Dashboard]
[Dashboard] --> [Meeting Summarizer]
[Dashboard] --> [NFR Platform]
[Dashboard] --> [Payload Generator]
[Dashboard] --> [Search Retrieval]
@enduml
```

> Copy the above PlantUML code into a renderer to visualize the diagrams.
