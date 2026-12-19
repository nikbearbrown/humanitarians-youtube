# Frictional log — JWT API & React Binding

## 2026-12-03 — the project update, in two aspect ratios

**What I was working on.** Wiring the React + Vite monitoring portal to the live JWT-protected FastAPI backend.

**What I tried, and what I expected.**
- I pointed `fetch("http://localhost:8000/token", ...)` from the React app using a JSON body (`JSON.stringify({ username, password })`), expecting FastAPI to return a JWT immediately.

**Where it resisted, and what I did next.**
- **CORS Preflight Rejection:** The browser blocked the very first request with a `No 'Access-Control-Allow-Origin' header` error because Vite (`5173`) and FastAPI (`8000`) are distinct origins. I added `CORSMiddleware` in `app/main.py` explicitly whitelisting `http://localhost:5173`.
- **422 Unprocessable Entity on Login:** FastAPI's `OAuth2PasswordRequestForm` does not accept `application/json`—it strictly expects `application/x-www-form-urlencoded`. Switching the React `loginAdmin` helper to use `URLSearchParams` resolved the `422` immediately.
- **Windows Vite Native Binding Crash:** Before even testing the API binding, `npm run dev` crashed with `Cannot find native binding` for `@rolldown/binding-win32-x64-msvc` due to an npm optional-dependencies bug on Windows. Wiping `node_modules` and `package-lock.json` and running a clean reinstall restored the dev server.

**What Claude contributed, and what I did with it.**
- Mine: Designing the `/dashboard/summary` response to match Week 13's mock contract so the table and KPI components required zero structural rewrites.
- Claude's: Catching the `URLSearchParams` requirement for FastAPI OAuth2 login, adding clean `401` auto-logout handling, and diagnosing the Windows `@rolldown` native binding install fix.

**What I understand now, and what I still do not.**
- Understood: Building against a strict mock data contract in Week 13 paid off massively—swapping mock data for live SQLite + JWT telemetry took minimal UI changes once CORS and OAuth2 form encoding were aligned.