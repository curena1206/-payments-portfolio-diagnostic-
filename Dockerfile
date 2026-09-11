FROM node:22.22.1-bookworm-slim AS web
WORKDIR /build
RUN corepack enable
COPY package.json pnpm-lock.yaml pnpm-workspace.yaml ./
RUN pnpm install --frozen-lockfile
COPY index.html tsconfig.json tsconfig.app.json tsconfig.node.json vite.config.ts eslint.config.js ./
COPY src ./src
RUN pnpm build

FROM python:3.12.12-slim-bookworm
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PFI_HOST=0.0.0.0 PORT=8765 PFI_DATABASE_PATH=/app/data/pfi.sqlite3 PFI_STATIC_ROOT=/app/dist/pfi
WORKDIR /app
RUN addgroup --system pfi && adduser --system --ingroup pfi pfi && mkdir -p /app/data && chown pfi:pfi /app/data
COPY --from=web /build/dist ./dist
COPY server ./server
USER pfi
EXPOSE 8765
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8765/readyz', timeout=2)"]
CMD ["python", "-m", "server.app"]
