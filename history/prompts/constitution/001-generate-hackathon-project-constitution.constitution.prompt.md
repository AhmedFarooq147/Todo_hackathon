---
id: 001
title: Generate Hackathon Project Constitution
stage: constitution
date: 2026-01-10
surface: "agent"
model: "gemini-pro"
feature: "none"
branch: "master"
user: "Faiqa"
command: "/sp.constitution"
labels: ["constitution", "hackathon"]
links:
  spec: "null"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
  - .specify/memory/constitution.md
tests:

---

## Prompt

/sp.constitution 

You are a senior software architect using **Spec-Kit Plus** standards.

Generate a **concise Software Project Constitution (SP Constitution)** in **Markdown format** for a multi-phase hackathon project.

## Project Overview
A Todo Management System that evolves from a Python console app to an AI-powered, cloud-native Kubernetes platform.

## Hackathon Phases
- **Phase I:** In-Memory Python Console App  
  - Tech: Python, Claude Code, Spec-Kit Plus  
  - Points: 100 | Due: Dec 7, 2025

- **Phase II:** Full-Stack Web App  
  - Tech: Next.js, FastAPI, SQLModel, Neon PostgreSQL  
  - Points: 150 | Due: Dec 14, 2025

- **Phase III:** AI Todo Chatbot  
  - Tech: OpenAI ChatKit, Agents SDK, MCP SDK  
  - Points: 200 | Due: Dec 21, 2025

- **Phase IV:** Local Kubernetes Deployment  
  - Tech: Docker, Minikube, Helm, kubectl-ai, kagent  
  - Points: 250 | Due: Jan 4, 2026

- **Phase V:** Cloud-Native Deployment  
  - Tech: Kafka, Dapr, DigitalOcean DOKS  
  - Points: 300 | Due: Jan 18, 2026

## Required Sections
- Project Title
- Vision
- Objectives
- Scope
- Phase-wise Features
- Architecture Overview (text only)
- Functional Requirements
- Non-Functional Requirements
- Assumptions & Constraints
- Deliverables
- Success Criteria
- Total Score (1,000)

## Writing Rules
- Markdown only
- Spec-Kit Plus tone
- Concise & structured
- No diagrams
- Suitable for hackathon submission

## Response snapshot

I have created the Software Project Constitution based on your project overview and saved it to `.specify/memory/constitution.md`.

## Outcome

- ✅ Impact: High - created the foundational project constitution.
- 🧪 Tests: N/A
- 📁 Files: 1 file created: .specify/memory/constitution.md
- 🔁 Next prompts: Implement the feature specification based on the updated constitution.
- 🧠 Reflection: The user provided a very detailed prompt which made it easy to generate the constitution.

## Evaluation notes (flywheel)

- Failure modes observed: N/A
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
