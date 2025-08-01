# Setup Instructions

## Prerequisites
- **Node.js** v18.x or higher
- **npm** v9.x or higher
- **Windows OS** (for batch scripts)
- **PlantUML** (optional, for rendering UML diagrams)

## Environment Variables
- No sensitive environment variables required for dashboard startup. Backend services may require their own configuration (see respective service docs).

## Installation

### 1. Clone the Repository
```sh
git clone <repo-url>
cd tGPT_Dashboard
```

### 2. Install Dependencies
```sh
npm install
```

### 3. Start the Frontend Dashboard
```sh
npm run dev
```

### 4. Launch Backend Services
Use the provided batch scripts to start each service:
- Meeting Summarizer: `start-meeting-summarizer.bat`
- NFR Platform: `start-nfr-platform.bat`
- Payload Generator: `start-payload-generator.bat`
- Search Retrieval: `start-search-retrieval.bat`
- All Services: `launch-all-services.bat`

### 5. Access the Dashboard
Open your browser and navigate to `http://localhost:5173` (default Vite port).

## Troubleshooting
- Ensure all services are running before using the dashboard features.
- For API/service errors, check the respective service logs.
