# Developer Setup Guide

This guide provides step-by-step instructions on how to set up and run the "Dockerized Python To-Do List App" locally on your machine.

## Prerequisites
Before you begin, ensure you have the following installed on your system:
1.  **Docker Desktop:** Download and install from [docker.com](https://www.docker.com/products/docker-desktop/). Ensure the Docker engine is running.
2.  **Git:** Installed for cloning the repository (if applicable).

## Setup Steps

### 1. Clone the Repository
If the project is hosted on Git, clone it to your local machine:
```bash
git clone <repository_url>
```
*(If you already have the folder downloaded, you can skip this step).*

### 2. Navigate into the Project Folder
Open your terminal or command prompt and change your directory to the project's root folder:
```bash
cd Docker-expi
```

### 3. Build and Run the Container
Use Docker Compose to build the image and start the container as a service:
```bash
docker-compose up --build
```
*Note: The `--build` flag ensures that Docker rebuilds the image if any changes were made to the `Dockerfile` or `requirements.txt`.*

### 4. Access the Application
Once the terminal shows that the Flask server is running, open your web browser and navigate to:
[http://localhost:5000](http://localhost:5000)

---

## Additional Commands

### How to Stop Containers
To stop the running application, go to the terminal where `docker-compose up` is running and press:
`CTRL + C`

Alternatively, you can open a new terminal in the same directory and run:
```bash
docker-compose down
```
This stops and removes the containers.

### How to Rebuild Containers
If you make changes to the source code (like `app.py`, HTML, or CSS), Docker Compose's volume mapping might pick it up automatically. However, if you add new Python packages or change the Dockerfile, you must rebuild:
```bash
docker-compose up --build
```
