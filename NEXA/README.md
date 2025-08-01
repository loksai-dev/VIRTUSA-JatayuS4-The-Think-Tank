# tGPT - Team Guidance & Productive Tool

A unified dashboard that combines all your AI-powered productivity tools in one place.

## 🚀 Features

- **DocuMind AI** - Intelligent Document Search & Retrieval System
- **AI Meeting Summarizer** - Convert audio recordings to meeting summaries
- **NFR Analysis Platform** - AI-Powered Non-Functional Requirements Analysis
- **Payload Generator** - Advanced API payload generation and testing

## 🛠️ Quick Start

### Option 1: Automatic Setup (Recommended)
```bash
# Run the complete setup script
setup-and-launch.bat
```

### Option 2: Manual Setup
```bash
# Install dependencies
npm install

# Start the dashboard
npm run dev
```

## 📋 Prerequisites

- Node.js (v16 or higher)
- Python (v3.8 or higher)
- Modern web browser

## 🎯 Individual Tool Access

Once the dashboard is running, you can:

1. **Start Services**: Click "Start Service" to initialize each tool
2. **Launch Tools**: Click "Launch" to open tools in new tabs

### Service Ports
- tGPT Dashboard: `http://localhost:3000`
- NFR Platform: `http://localhost:3001`
- Payload Generator: `http://localhost:3002`
- Search Retrieval: `http://localhost:8501`

## 🔧 Manual Service Commands

### DocuMind AI (Streamlit)
```bash
cd ../Search_retrival_OB1
streamlit run app.py --server.port 8501
```

### NFR Analysis Platform (React)
```bash
cd ../NFR_OB4
npm run dev:3001
```

### Payload Generator (React)
```bash
cd ../PayloadGenerator_OB2
npm run dev
```

### Meeting Summarizer (HTML)
Open `../MeetingSummarizer_OB3/meeting_summarizer.html` in your browser

## 🎨 Tech Stack

- **Frontend**: React + TypeScript + Tailwind CSS
- **Animations**: Framer Motion
- **Icons**: Lucide React
- **Build Tool**: Vite

## 📁 Project Structure

```
tGPT_Dashboard/
├── src/
│   ├── components/
│   │   ├── Dashboard.tsx
│   │   └── Layout.tsx
│   ├── App.tsx
│   ├── main.tsx
│   └── index.css
├── public/
├── package.json
├── setup-and-launch.bat
└── README.md
```

## 🚨 Troubleshooting

### Common Issues

1. **Port conflicts**: Make sure ports 3000, 3001, 3002, and 8501 are available
2. **Dependencies**: Run `npm install` in each project directory
3. **Python packages**: Install requirements with `pip install -r requirements.txt`

### Manual Installation

If automatic setup fails, install dependencies manually:

```bash
# Main dashboard
npm install

# NFR Platform
cd ../NFR_OB4
npm install

# Payload Generator
cd ../PayloadGenerator_OB2
npm install

# Python dependencies
cd ../Search_retrival_OB1
pip install -r requirements.txt

cd ../MeetingSummarizer_OB3
pip install -r requirements.txt
```

## 🤝 Support

For issues or questions, please check the individual project documentation in each folder or contact the development team.

---

**tGPT** - Empowering teams with AI-driven productivity tools 🚀
