# TeamFlow AI Setup Instructions

## 🚀 Complete Setup Guide

### Method 1: One-Click Launch (Recommended)
1. Double-click `TeamFlow-Launcher.bat`
2. Choose option `[7] Setup All Dependencies`
3. Then choose option `[1] Launch TeamFlow AI Dashboard`

### Method 2: Quick Dashboard Start
1. Double-click `start-dashboard.bat`
2. Wait for the dashboard to load at `http://localhost:3000`

### Method 3: Manual Setup
```bash
# Install dashboard dependencies
npm install

# Start the dashboard
npm run dev
```

## 🎯 Access Points

Once running, you can access:

- **Main Dashboard**: http://localhost:3000
- **Individual Services**: Use the dashboard to launch each tool directly

## 🔧 Individual Service Commands

From the dashboard, click "Launch Tool" for each service, or run manually:

### DocuMind AI (Search Retrieval)
```bash
cd ../Search_retrival_OB1
streamlit run app.py --server.port 8501
```

### NFR Analysis Platform
```bash
cd ../NFR_OB4
npm run dev:3001
```

### Payload Generator
```bash
cd ../PayloadGenerator_OB2
npm run dev
```

### Meeting Summarizer
Open `../MeetingSummarizer_OB3/meeting_summarizer.html` in browser

## 📊 Service Status

The dashboard shows:
- ✅ Service type (React/Streamlit/HTML)
- 🌐 Port numbers and URLs
- 🚀 Quick launch buttons

## 🛠️ Troubleshooting

### Common Issues:
1. **Port conflicts**: Change ports in respective configs
2. **Dependencies**: Run setup scripts for each project
3. **Python packages**: Install with `pip install -r requirements.txt`
4. **Node modules**: Run `npm install` in React project folders

### Service-Specific Help:
- Check individual README files in each project folder
- Use the built-in help commands in each service
- Review the project documentation files

## 🎨 Dashboard Features

- **Modern UI**: Beautiful gradient design with animations
- **Unified Control**: Launch all services from one place
- **Quick Access**: Direct links to all tools
- **Instructions**: Built-in setup and usage guides

---

**Happy Coding with TeamFlow AI!** 🚀
