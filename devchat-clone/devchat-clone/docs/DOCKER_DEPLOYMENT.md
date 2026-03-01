# Frontend Docker & Container Optimization

## Multi-Stage Dockerfile (Recommended)

```dockerfile
# Stage 1: Build
FROM node:20-alpine AS builder

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci --only=production && \
    npm cache clean --force

# Copy source code
COPY . .

# Build application
RUN npm run build

# Stage 2: Runtime
FROM node:20-alpine

# Install serve to run production build
RUN npm install -g serve

WORKDIR /app

# Copy built application from builder
COPY --from=builder /app/build ./build

# Expose port
EXPOSE 3000

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD serve -s build -l 3000 --no-clipboard &>/dev/null && echo "OK" || exit 1

# Start application
CMD ["serve", "-s", "build", "-l", "3000"]
```

## Build Optimization Tips

### 1. Use `.dockerignore`
```dockerfile
node_modules
npm-debug.log
build
.git
.gitignore
README.md
.env.local
.env.*.local
coverage
.vscode
.idea
```

### 2. Layer Caching
- Put least-changing files first
- Dependencies change less than code
- Benefits from Docker layer caching

### 3. Alpine Linux
- Uses `node:20-alpine` for smaller base image
- Reduces image size from ~1.3GB to ~200MB

### 4. Multi-Stage Build
- First stage: Build (can be discarded)
- Second stage: Runtime (only production files)
- Final image ~150MB vs ~1.3GB with all build tools

### 5. Production Optimization
```bash
# Before building image
npm ci --only=production  # Install only production dependencies
npm cache clean --force   # Clean npm cache
```

## Local Testing

### Build Image
```bash
docker build -t devchat-frontend:latest .
```

### Run Container
```bash
docker run -p 3000:3000 \
  -e REACT_APP_BACKEND_URL=https://api.devchat.app \
  devchat-frontend:latest
```

### Check Image Size
```bash
docker images | grep devchat-frontend
```

Expected: ~150-200MB for production build

## Kubernetes Deployment

### Deployment Configuration
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: devchat-frontend
spec:
  replicas: 2
  selector:
    matchLabels:
      app: devchat-frontend
  template:
    metadata:
      labels:
        app: devchat-frontend
    spec:
      containers:
      - name: frontend
        image: devchat-frontend:latest
        ports:
        - containerPort: 3000
        env:
        - name: REACT_APP_BACKEND_URL
          valueFrom:
            configMapKeyRef:
              name: devchat-config
              key: backend-url
        resources:
          requests:
            memory: "128Mi"
            cpu: "100m"
          limits:
            memory: "256Mi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /
            port: 3000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /
            port: 3000
          initialDelaySeconds: 5
          periodSeconds: 5
```

### Service Configuration
```yaml
apiVersion: v1
kind: Service
metadata:
  name: devchat-frontend
spec:
  type: LoadBalancer
  selector:
    app: devchat-frontend
  ports:
  - protocol: TCP
    port: 80
    targetPort: 3000
```

## Docker Compose (Development)

```yaml
version: '3.8'

services:
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    ports:
      - "3000:3000"
    environment:
      REACT_APP_BACKEND_URL: http://backend:5000
      REACT_APP_ENV: development
    depends_on:
      - backend
    volumes:
      - ./frontend/src:/app/src
    command: npm start

  backend:
    # ... backend configuration
```

## Performance Considerations

### Runtime Memory
- Request: 128Mi
- Limit: 256Mi
- Node.js with React build: ~100-150MB

### CPU
- Request: 100m (0.1 CPU)
- Limit: 500m (0.5 CPU)
- Sufficient for chat application

### Startup Time
- Container startup: <5s
- Health check: 5s initial delay
- Readiness: 5s initial delay

## Security Best Practices

1. **Non-Root User**
```dockerfile
RUN addgroup -g 1001 -S nodejs
RUN adduser -S nextjs -u 1001
USER nextjs
```

2. **Read-Only File System**
```yaml
securityContext:
  readOnlyRootFilesystem: true
  runAsNonRoot: true
  runAsUser: 1001
```

3. **Resource Limits**
```yaml
resources:
  limits:
    memory: "256Mi"
    cpu: "500m"
```

## Monitoring

### Logs
```bash
docker logs <container_id>
kubectl logs <pod_name>
```

### Health Check
```bash
docker exec <container_id> curl http://localhost:3000
```

### Performance Metrics
```bash
docker stats
kubectl top pods
```

## Registry Configuration

### Docker Hub
```bash
docker login
docker tag devchat-frontend:latest username/devchat-frontend:latest
docker push username/devchat-frontend:latest
```

### GitHub Container Registry
```bash
docker login ghcr.io
docker tag devchat-frontend:latest ghcr.io/username/devchat-frontend:latest
docker push ghcr.io/username/devchat-frontend:latest
```

## Troubleshooting

### Container Won't Start
```bash
docker logs <container_id>
```

### Health Check Failing
- Verify port 3000 is exposed
- Check environment variables
- Verify `serve` command correct

### High Memory Usage
- Check for memory leaks in React components
- Monitor with Chrome DevTools
- Implement lazy loading

## Resources

- [Node.js Docker Best Practices](https://nodejs.org/en/docs/guides/nodejs-docker-webapp/)
- [Docker Multi-Stage Builds](https://docs.docker.com/build/building/multi-stage/)
- [Kubernetes Deployment Guide](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
