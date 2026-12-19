# Cloud-Native Distributed Application Deployment

## 1. Project Overview

This project focuses on developing and deploying a
cloud-native distributed application using containerization,
orchestration and automated CI/CD infrastructure.

The application is developed using Python and FastAPI,
containerized using Docker and deployed using Kubernetes.

Jenkins is used to automate the continuous integration
and continuous deployment pipeline.

## 2. Objectives

1. Develop a distributed web application.
2. Containerize the application using Docker.
3. Configure multi-container deployment using Docker Compose.
4. Deploy application services using Kubernetes.
5. Automate software builds and testing using Jenkins.
6. Implement health checks and service monitoring.
7. Improve scalability and deployment reliability.

## 3. Technologies Used

- Python
- FastAPI
- Docker
- Docker Compose
- Kubernetes
- Jenkins
- Linux
- Pytest
- YAML

## 4. Project Architecture

Developer
    |
    v
Git Repository
    |
    v
Jenkins CI/CD Pipeline
    |
    v
Automated Testing
    |
    v
Docker Image Build
    |
    v
Container Registry
    |
    v
Kubernetes Deployment
    |
    v
Kubernetes Service
    |
    v
Running Application

## 5. Main Components

### Dockerfile

Defines the application container environment.

### Docker Compose

Coordinates multiple application services.

### Jenkinsfile

Automates building, testing and deployment stages.

### FastAPI Application

Provides REST API endpoints.

### Kubernetes Deployment

Manages application replicas and container deployment.

### Kubernetes Service

Provides network access to application pods.

## 6. Installation

Install Python, Docker and Git.

Install project dependencies:

pip install -r requirements.txt

## 7. Run Application

uvicorn main:app --reload

Open:

http://localhost:8000

API documentation:

http://localhost:8000/docs

## 8. Docker Execution

docker build -t cloud-native-api .

docker run -p 8000:8000 cloud-native-api

## 9. Docker Compose

docker compose up --build

## 10. Kubernetes Deployment

kubectl apply -f api-deployment.yaml

kubectl apply -f api-service.yaml

## 11. CI/CD

Configure Jenkins with Docker access and the
repository's Jenkinsfile.

The pipeline performs:

- Source checkout
- Dependency installation
- Automated testing
- Docker image building
- Container verification
- Deployment stage

## 12. Expected Outcome

A containerized, scalable and automated application
deployment environment with reproducible builds,
health monitoring and continuous integration.
