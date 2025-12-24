# Macy’s Agentic AI Platform

This repository contains a production-grade, agentic AI system designed to support internal retail operations through natural language interaction.

## Architecture
- Streamlit UI for non-technical users
- FastAPI backend exposing typed REST APIs
- Agentic AI core with intent detection and tool selection
- Dockerized services for reproducibility
- Kubernetes manifests for scalable deployment

## Tech Stack
- Python
- Streamlit
- FastAPI
- Docker
- Kubernetes

## Features
- Intent-based agent reasoning (summarization, risk extraction, policy answers)
- Deterministic, non-hallucinatory responses
- UI–backend separation for scalability
- Cloud-ready deployment patterns

## Running Locally
1. Run backend: `uvicorn api.main:app --reload`
2. Run UI: `streamlit run ui/streamlit_app.py`

## Deployment
- Dockerized UI and backend
- Kubernetes Deployments and Services included in `/k8s`

This project focuses on **real-world AI system design**, not just model demos.
