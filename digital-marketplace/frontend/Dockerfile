# syntax=docker/dockerfile:1
# Multi-stage: build with the full toolchain, ship only production dependencies and the build output; no npm, corepack or yarn at runtime.
FROM node:22-slim AS build
WORKDIR /web
COPY package*.json ./
RUN npm ci
COPY . .
ARG BACKEND_URL=http://api:8000
ENV BACKEND_URL=$BACKEND_URL
RUN npm run build && npm prune --omit=dev \
 # `next` lists @playwright/test as an optional peer, so prune keeps the test tooling; neither it nor the musl (Alpine) binaries are used on Debian at runtime
 && rm -rf node_modules/@playwright node_modules/playwright node_modules/playwright-core node_modules/@next/swc-linux-x64-musl node_modules/@img/*musl* node_modules/.cache

FROM node:22-slim AS runtime
ENV NODE_ENV=production BACKEND_URL=http://api:8000 NEXT_TELEMETRY_DISABLED=1
# Debian security updates since the base image; the npm CLI (and its bundled libraries), corepack and yarn are not needed to run `next start`.
RUN apt-get update && apt-get -y upgrade && rm -rf /var/lib/apt/lists/* \
 && rm -rf /usr/local/lib/node_modules /usr/local/bin/npm /usr/local/bin/npx /usr/local/bin/corepack /usr/local/bin/yarn /usr/local/bin/yarnpkg /opt/yarn-v* \
 && mkdir -p /web && chown node:node /web
WORKDIR /web
COPY --from=build --chown=node:node /web/package.json /web/next.config.mjs ./
COPY --from=build --chown=node:node /web/node_modules ./node_modules
COPY --from=build --chown=node:node /web/.next ./.next
USER node
EXPOSE 3000
HEALTHCHECK --interval=15s --timeout=5s --retries=5 CMD ["node", "-e", "fetch('http://127.0.0.1:3000/').then(r=>process.exit(r.status<500?0:1)).catch(()=>process.exit(1))"]
CMD ["node", "node_modules/next/dist/bin/next", "start", "-p", "3000"]
