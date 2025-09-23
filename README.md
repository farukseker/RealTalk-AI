# English scenario practices with AI

fast-api, gemini, AI, nuxt, vue, pwa

AI-Powered English Scenario Practice App
This project is an interactive English practice platform built with FastAPI (backend) and Nuxt (frontend). Users engage in AI-driven conversations based on real-life scenarios, progressing step by step to practice speaking naturally. The system evaluates responses, provides instant feedback, and helps users improve their language skills. With voice input/output support and scenario levels for different proficiency stages, it delivers a fun and effective learning experience.

---

![APP](.preview/ailog.png)| English scenario practices with AI |
|---|---

> preview - demo video [![banner](.preview/ytbannerwordai.png)](https://youtu.be/n6RCx6coDXk)

---

# run with docker 
```bash
docker compose up -d
```

# run only fast api

## install 

```bash
uv add -r requirements.txt
```

## run 

```bash
uv run uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

# run only nuxt app

```bash
cd frontend 
npm run dev --host 0.0.0.0 --port 8080
```

![app view](.preview/app.png)