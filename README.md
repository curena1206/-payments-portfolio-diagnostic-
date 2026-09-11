# Payments Franchise Index

Production implementation of the governed 43-construct, eight-dimension Payments Franchise Index. The product runs the unchanged closed Phase 2 Python engine v0.4.0 behind a same-origin API; the browser contains no scoring or result-generation logic.

## Architecture

- React/Vite application: Home, one-question Assessment, Web Results, dimension drill-down, Examination Agenda and report access.
- Python standard-library HTTP service: session/CSRF boundary, governed response validation, closed-engine execution and static delivery.
- SQLite: session-scoped drafts and immutable canonical completed results, initialized through schema migration 1.
- PDF service: creates the Detailed PFI Report from the identical stored canonical result returned to Web Results. Dense agendas add pages rather than dropping governed entries.
- Closed engine: `server/closed_engine` is byte-verified against its authoritative v0.4.0 manifest and pinned production hashes at startup.

## Local development

Requirements: Node.js 22+, pnpm 11.19.0 and Python 3.12+.

```sh
pnpm install --frozen-lockfile
python3 -m pip install -r requirements-dev.txt
pnpm build
PFI_SESSION_SECRET=development-secret-at-least-32-characters python3 -m server.app --dev
```

Open `http://127.0.0.1:8765/pfi/`. During frontend-only development, run `pnpm dev` alongside `pnpm dev:server`; Vite proxies the same-origin API.

## Verification

```sh
pnpm verify
pnpm test:e2e
```

`pnpm verify` runs lint, TypeScript, browser-component contracts, API/persistence tests, all 75 closed-engine tests and the production build. Browser E2E tests exercise the complete 43-question journey against the production server.

## Production deployment

1. Copy `.env.example` to a secret-managed deployment environment and set a random `PFI_SESSION_SECRET` of at least 32 characters.
2. Build the container with `docker build -t pfi:1.0.0 .`.
3. Mount durable storage at `/app/data`; loss of that volume removes saved assessments and results.
4. Serve the container behind TLS at `/pfi/`. Keep the API and UI on the same origin. The application sets Secure, HttpOnly, SameSite cookies in production.
5. Route liveness and readiness probes to `/healthz` and `/readyz`.

`docker compose up --build` is provided for a single-host deployment. Back up the SQLite volume consistently (filesystem snapshot or SQLite online backup) and retain it across releases. No credentials or respondent evidence are emitted to client logs.

## Governing boundaries

Structural N/A is accepted only for BL1 and BL2. Intentional Choice path metadata is accepted only for NS1, NS2 and NS3 and cannot recode Levels 0–2. The engine produces only the Standard PFI Composite, the governed classification, eight Dimension Results, Signals, governed relationship evaluations, exact-configuration activations and the Examination Agenda. It does not generate diagnosis, severity, priority or recommendations.
