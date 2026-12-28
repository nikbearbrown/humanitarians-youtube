# Frictional log — Full-Stack Docker & Nginx

## 2026-12-10 — the project update, in two aspect ratios

**What I was working on.** Packaging the React Monitoring Dashboard into a production Docker container behind an Nginx reverse proxy and integrating it into `docker-compose.yml`.

**What I tried, and what I expected.**
- I initially built the container without a `.dockerignore` and passed `VITE_API_URL` only as a runtime `environment:` variable in `docker-compose.yml`, expecting the compiled React bundle to pick up `/api` automatically.

**Where it resisted, and what I did next.**
- **Build-Time vs. Runtime Env Vars:** Vite bakes `import.meta.env.VITE_*` variables into the static JavaScript bundle during `npm run build`, not at container startup. Passing `VITE_API_URL` as a Docker build `ARG` (mapped to `ENV` before `npm run build`) fixed the API routing immediately.
- **Cross-OS `node_modules` Contamination:** Without a `.dockerignore`, Docker copied Windows-compiled `node_modules` into the Linux Alpine builder, triggering native binding errors. Adding `node_modules` to `dashboard/.dockerignore` and using `npm ci` inside Linux resolved it cleanly.
- **UI Contrast Polish Before Packaging:** Before freezing the production image, Vite's default `index.css` was overriding `h1`/`h2` headings to dark text on the dark-mode canvas. Clearing `index.css` and enforcing `#ffffff` headings with generous card padding made the production portal crisp and legible.

**What Claude contributed, and what I did with it.**
- Mine: Moving the entire five-container stack to single-command orchestration behind port 3000 and unifying the visual contrast before containerizing.
- Claude's: The `nginx.conf` `/api/` trailing-slash `proxy_pass` rule, the build-time `ARG VITE_API_URL` pattern for Vite, and the `.dockerignore` guard against Windows native bindings.

**What I understand now, and what I still do not.**
- Understood: Frontend environment variables in Vite are compile-time constants, not runtime container variables—and a reverse proxy turns a multi-origin CORS problem into clean same-origin routing.