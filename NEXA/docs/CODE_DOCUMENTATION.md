# Code-Level Documentation

## Main Components

### App.tsx
- **Purpose:** Root component managing routing and global state.
- **Inputs:** None directly; wraps child components.
- **Outputs:** Renders dashboard and layout.
- **Key Methods:**
  - Renders `Layout` and `Dashboard` components.

### main.tsx
- **Purpose:** Entry point for React app; mounts `App` to DOM.
- **Inputs:** None.
- **Outputs:** Renders `App` into `index.html`.
- **Key Methods:**
  - `ReactDOM.createRoot` and `root.render(<App />)`

### components/Dashboard.tsx
- **Purpose:** Main dashboard UI; displays service status, controls, and data.
- **Inputs:** Props for service data (if any), internal state.
- **Outputs:** Renders dashboard widgets and controls.
- **Key Methods:**
  - Service status fetch
  - User action handlers (start/stop services)

### components/Layout.tsx
- **Purpose:** Provides page layout, navigation, and structure.
- **Inputs:** Children components.
- **Outputs:** Renders navigation and wraps content.
- **Key Methods:**
  - Navigation rendering
  - Layout composition

## Batch Scripts
- **Purpose:** Start/stop backend services.
- **Inputs:** None (run as standalone scripts).
- **Outputs:** Launches Node.js services.
- **Key Scripts:**
  - `start-meeting-summarizer.bat`
  - `start-nfr-platform.bat`
  - `start-payload-generator.bat`
  - `start-search-retrieval.bat`
  - `launch-all-services.bat`
