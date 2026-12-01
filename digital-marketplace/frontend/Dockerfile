FROM node:22-slim AS build
WORKDIR /web
COPY package*.json ./
RUN npm ci
COPY . .
ARG BACKEND_URL=http://api:8000
ENV BACKEND_URL=$BACKEND_URL
RUN npm run build
FROM node:22-slim
WORKDIR /web
ENV NODE_ENV=production BACKEND_URL=http://api:8000
COPY --from=build /web ./
RUN mkdir -p .next/cache && chown -R node:node .next/cache   # Next.js data cache must be writable by the non-root user
USER node
EXPOSE 3000
CMD ["npm", "start"]
