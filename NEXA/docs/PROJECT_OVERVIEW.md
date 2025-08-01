# Project Overview

## Purpose

tGPT Dashboard is a unified interface for managing, monitoring, and interacting with multiple AI-powered services within the TeamFlowAI ecosystem. It streamlines workflows for project teams by providing real-time insights, service controls, and collaborative tools.

## Technology Stack
- **Frontend:** React, TypeScript, Tailwind CSS, Vite
- **Backend:** Node.js (service launchers via batch scripts), REST APIs
- **Other:** PostCSS, PlantUML (for documentation)

## High-Level Architecture
- **Frontend (Dashboard):** Provides a single-page application (SPA) for users to interact with various services.
- **Service Launchers:** Batch scripts to start/stop backend services (Meeting Summarizer, NFR Platform, Payload Generator, Search Retrieval).
- **Backend Services:** Each service runs independently and exposes REST APIs for communication.
- **Public Assets:** Static files and icons for UI.

The dashboard orchestrates service status, user actions, and data retrieval via API calls and service launch scripts.
