# Folder Structure

```
tGPT_Dashboard/
├── index.html                # Main HTML entry point
├── package.json              # Project metadata and dependencies
├── README.md                 # Project readme
├── tsconfig.json             # TypeScript configuration
├── vite.config.ts            # Vite build configuration
├── tailwind.config.js        # Tailwind CSS configuration
├── postcss.config.js         # PostCSS configuration
├── *.bat                     # Batch scripts to launch backend services
├── public/
│   └── tgpt-icon.svg         # Dashboard icon
├── src/
│   ├── App.tsx               # Main React app component
│   ├── index.css             # Global styles
│   ├── main.tsx              # React entry point
│   └── components/
│       ├── Dashboard.tsx     # Dashboard UI and logic
│       └── Layout.tsx        # Layout and navigation
```

## Description
- **index.html**: Loads the React app.
- **package.json**: Lists dependencies and scripts.
- **README.md**: Project overview and usage.
- **tsconfig.json**: TypeScript settings.
- **vite.config.ts**: Vite build tool config.
- **tailwind.config.js**: Tailwind CSS setup.
- **postcss.config.js**: PostCSS plugin config.
- **.bat files**: Scripts to start backend services.
- **public/**: Static assets for the dashboard.
- **src/**: Source code for the frontend app.
  - **App.tsx**: Main app logic and routing.
  - **index.css**: Global styles.
  - **main.tsx**: React root rendering.
  - **components/**: Reusable UI components.
    - **Dashboard.tsx**: Dashboard logic/UI.
    - **Layout.tsx**: Page layout/navigation.
