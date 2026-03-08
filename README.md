<h1 align="center">Dockerized Python To-Do List App 📝🐳</h1>

<p align="center">
  <em>A simple, robust, and containerized CRUD application tailored for easy deployment.</em>
</p>

## 📌 Project Overview
This project is a beginner-friendly web application designed to help users manage their daily tasks. Built with Python and Flask, the app provides a minimal web interface for adding, viewing, completing, and deleting tasks.

It was fundamentally designed to demonstrate **containerization**. By utilizing Docker and `docker-compose`, the entire environment (including the embedded SQLite database) is packaged to run identically across Windows, macOS, and Linux without the "it works on my machine" problem.

## 🛠️ Technology Stack
- **Backend:** Python (3.11-slim image) & Flask Framework
- **Frontend:** HTML5, CSS3, Jinja2 Templating
- **Database:** SQLite3 for local persistence
- **DevOps:** Docker & Docker Compose

## ✨ Key Features
- **Intuitive UI:** A clean, easy-to-use interface.
- **Full CRUD:** Create, Read, Update, and Delete functionalities.
- **Portability:** Containerized so it works out-of-the-box via Docker.
- **Auto Data-Generation:** The application generates a fresh SQLite database upon initial startup if one is not detected.

## 🚀 Quick Start Instructions (Using Docker)
To get this application running smoothly without installing any Python dependencies locally, follow these steps:

**1. Prerequisites**
* Ensure you have [Git](https://git-scm.com/) installed.
* Ensure you have [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.

**2. Clone and Run**
Open your terminal and execute:
```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/docker-todo-app.git

# Navigate into the project folder
cd docker-todo-app

# Build the Docker image and start the container
docker-compose up --build
```

**3. Test the Application**
Once the terminal indicates the server is active, open your browser and navigate to:
[http://localhost:5000](http://localhost:5000)

---

## 📂 Project Structure
```text
project-root/
├── app/
│   ├── app.py              # Main Flask logic and Routing
│   ├── templates/
│   │   └── index.html      # Jinja2 Layout Template
│   ├── static/
│   │   └── style.css       # Visual styling
│   └── database.db         # SQLite instance (Automatically generated/GitIgnored)
├── requirements.txt        # Backend dependencies
├── Dockerfile              # Container image build instructions
├── docker-compose.yml      # Orchestration instructions
├── README.md               # Overview document
├── DEVELOPER_SETUP.md      # Extended setup guide
└── PROJECT_DOCUMENTATION.md# Formal academic project report
```

---
*Created as part of a DevOps/Containerization College Assignment.*
