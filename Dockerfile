# Stage 1: Build Next.js static files
FROM node:22-alpine AS frontend-builder
WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
# Next.js build requires .env files for NEXT_PUBLIC_ variables
RUN npm run build

# Stage 2: Python Runner
FROM python:3.12-slim
WORKDIR /app

# Install Node.js runtime in the Python image
RUN apt-get update && apt-get install -y curl && \
    curl -fsSL https://deb.nodesource.com/setup_22.x | bash - && \
    apt-get install -y nodejs && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the standalone build (this includes a minimal node_modules)
COPY --from=frontend-builder /app/.next/standalone ./
# Copy static assets and public files needed at runtime
COPY --from=frontend-builder /app/.next/static ./.next/static
COPY --from=frontend-builder /app/public ./public

# Copy Python API code
COPY api/ ./api/
# Copy environment files for runtime use (Clerk keys, OpenAI keys, etc.)
COPY .env* ./

# Only expose the Next.js port. FastAPI stays internal on 8000.
EXPOSE 3000

# Start both processes. Next.js handles the proxying to 8000 via its config.
CMD ["sh", "-c", "HOSTNAME=0.0.0.0 node server.js & uvicorn api.index:app --host 127.0.0.1 --port 8000"]