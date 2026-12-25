# Explainer — Reverse Proxies & Multi-Stage Containers in Production AI

**Week:** 07 Dec – 13 Dec 2026
**Type:** STEM AI Explainer

- **Drive:** https://drive.google.com/drive/folders/1-l7WtN8Y3whxgUYlAVgvfp9FflZSxqie

## What it covers
How reverse proxies (like Nginx) act as a single edge entry point to route traffic and shield internal AI services, how multi-stage Docker builds strip out compilers and build dependencies to reduce image size and attack surface, and why development servers should never be deployed in production.

## Why this topic, this week
Pairs directly with the Week 15 Work update where we packaged our React dashboard with a multi-stage Dockerfile and Nginx reverse proxy. While the Work video walks through `Dockerfile` and `nginx.conf`, this explainer covers the underlying systems-architecture principles behind production deployment.

## Limits
- Source files for the video: see the Drive folder.