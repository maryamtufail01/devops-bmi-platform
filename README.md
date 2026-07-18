# DevOps BMI Platform

A Flask-based BMI Calculator containerized with Docker to demonstrate practical DevOps concepts and production-ready deployment practices.

> **Note:** The objective of this repository is to practice DevOps engineering by deploying and managing an existing application rather than developing the application itself.

---

## Features

- Calculate Body Mass Index (BMI)
- Responsive web interface
- Dockerized application
- Production-ready Gunicorn server
- Lightweight Python Docker image

---

## Tech Stack

- Python
- Flask
- Gunicorn
- Docker
- HTML
- CSS

---

## Project Structure

```text
.
├── app.py
├── bmi.wsgi
├── Dockerfile
├── requirements.txt
├── static/
├── templates/
└── README.md
```

---

## Run Locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

---

## Run with Docker

Build the image:

```bash
docker build -t devops-bmi-platform .
```

Run the container:

```bash
docker run -d -p 8000:8000 devops-bmi-platform
```

---

## Future Improvements

- Docker Compose (Next Milestone)
- GitHub Actions CI/CD
- AWS EC2 Deployment
- Nginx Reverse Proxy
- HTTPS with Let's Encrypt
- Monitoring and Logging

---

## Git Branches

This project demonstrates a feature branch workflow using Git.
