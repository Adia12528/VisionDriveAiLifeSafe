# Quick Reference - Deployment Commands

## 🚀 Render Deployment (Recommended)

### Pre-Deployment Checks
```bash
# Run verification script
./scripts/render-precheck.sh       # Linux/Mac
scripts\render-precheck.bat        # Windows

# Clean local project (removes 940MB)
./scripts/cleanup-render.sh        # Linux/Mac
scripts\cleanup-render.bat         # Windows

# Check project size
du -sh .                           # Linux/Mac (should be <150MB)
Dir /S /H                          # Windows
```

### Deploy
```bash
# Step 1: Commit changes
git add .
git commit -m "Ready for Render deployment"

# Step 2: Push to GitHub
git push origin main

# Step 3: Render automatically deploys on git push
# Monitor at: https://dashboard.render.com
```

### Monitor
```bash
# View deployment logs (in browser)
# Render Dashboard → Services → devchat-frontend → Logs

# Once deployed, visit:
https://your-service-name.onrender.com
```

## 📦 Vercel Deployment

### Deploy Frontend
```bash
npm run deploy:vercel
# Or use Vercel CLI:
vercel
```

### Environment Variables
```
REACT_APP_BACKEND_URL=https://your-backend.onrender.com
REACT_APP_ENV=production
```

## 🐳 Docker Commands

### Build Image
```bash
# Build with render optimization
docker build -f frontend/Dockerfile.render -t devchat-frontend:latest .

# Check image size
docker images | grep devchat-frontend
# Should show ~200-300MB
```

### Run Container
```bash
docker run -p 3000:3000 \
  -e REACT_APP_BACKEND_URL=https://api.example.com \
  devchat-frontend:latest

# Test accessibility
curl http://localhost:3000
```

### Push to Registry
```bash
# Docker Hub
docker tag devchat-frontend:latest username/devchat-frontend:latest
docker push username/devchat-frontend:latest

# GitHub Container Registry
docker tag devchat-frontend:latest ghcr.io/username/devchat-frontend:latest
docker push ghcr.io/username/devchat-frontend:latest
```

## 📋 Build & Development

### Local Development
```bash
npm start                          # Start dev server
npm test                           # Run tests
npm run build                      # Production build
npm run preview                    # Preview production build locally
```

### Bundle Analysis
```bash
npm run build:analyze              # Interactive bundle analyzer
npm run build:size                 # Show build size
npm run build:report               # Detailed build report
```

### Performance Checking
```bash
npm run preview                    # Test production build
# Visit http://localhost:3000
# Check DevTools → Network, Performance, Lighthouse
```

## 🔧 Project Maintenance

### Update Dependencies
```bash
npm update                         # Update all packages
npm audit                          # Check security issues
npm audit fix                      # Fix vulnerabilities
npm audit fix --audit-level=moderate  # Fix moderate+ issues
```

### Clean Cache
```bash
npm cache clean --force
rm -rf node_modules package-lock.json
npm install

# Or on Windows:
rmdir /s node_modules
del package-lock.json
npm install
```

## 📍 Directory Navigation

```bash
# View file structure
docs/                              # All documentation (9 files)
scripts/                           # All deployment scripts (4 files)
frontend/                          # React frontend
backend/                           # Express backend
.renderignore                      # Render exclusions
render.yaml                        # Render config
```

## 📚 Important Files Location

| File | Location | Purpose |
|------|----------|---------|
| Render Config | `render.yaml` | Deployment settings |
| Render Exclusions | `.renderignore` | Skip 400MB+ files |
| Vercel Config | `vercel.json` | Vercel settings |
| Frontend Build | `frontend/Dockerfile.render` | Optimized image |
| Backend Build | `backend/Dockerfile.render` | Optimized image |
| Deployment Guide | `docs/RENDER_DEPLOYMENT_QUICK_START.md` | Quick start |
| Size Details | `docs/RENDER_SIZE_OPTIMIZATION.md` | Technical info |

## 🔍 Troubleshooting Commands

### Check Build Size
```bash
# After building
du -sh build/                      # Total build size
du -sh frontend/build/             # Frontend build size
npm run build:analyze              # Interactive analysis
```

### Check App Size
```bash
du -sh .                           # Total project (should be <150MB)
du -sh frontend/node_modules/      # Frontend deps
du -sh backend/node_modules/       # Backend deps
```

### Check Docker Image
```bash
docker images | grep devchat       # View image size
docker inspect devchat-frontend:latest | grep "Size"  # Detailed size
```

### Test Production Build
```bash
npm run build                      # Create production build
npm run preview                    # Run local preview
# Visit http://localhost:3000
```

### Check WebSocket Connection
```bash
# In browser console:
# Should see WebSocket connection messages
# If not, check:
# 1. Backend URL in environment variables
# 2. Backend service is running
# 3. CORS configured on backend
```

## 🚨 Emergency Commands

### Rollback Last Commit
```bash
git revert HEAD                    # Undo last commit (safe)
# Or
git reset --hard HEAD~1            # Force restore (loses changes)
```

### Force Clean Rebuild
```bash
rm -rf node_modules build .cache  # Delete cache
npm ci                             # Fresh install
npm run build                      # Rebuild
```

### Reset to Remote Version
```bash
git fetch origin
git reset --hard origin/main
```

## 📊 Performance Checks

### Lighthouse Audit (Browser)
1. Open DevTools (F12)
2. Go to Lighthouse tab
3. Click "Analyze page load"

### Monitor Performance (Browser)
1. DevTools → Network tab
2. Look for:
   - No 404 errors
   - Response time <200ms
   - Gzip compression enabled

### Check Core Web Vitals
```bash
# View in page console
window.CrUX  # Chrome User Experience Report

# Or visit
https://pagespeed.web.dev
```

## 🔐 Security Checks

### Update All Dependencies
```bash
npm update
npm audit fix
```

### Check for Vulnerabilities
```bash
npm audit                          # Check issues
npm audit fix                      # Auto-fix

# For backend
cd backend && npm audit
cd backend && npm audit fix
```

### Environment Variable Security
```bash
# Never commit .env files
# Use .env.example as template
# Set real values in deployment platform
```

## 📝 Git Commands

### Regular Workflow
```bash
# Check status
git status

# Stage changes
git add .                          # Add all files
git add -A                         # Add all including deletions

# Commit
git commit -m "Descriptive message"

# Push
git push origin main               # Push to main branch
git push origin develop -u         # Push new branch

# Pull
git pull origin main               # Get latest changes
```

### Pre-Deployment Workflow
```bash
# Update from remote
git fetch origin
git pull origin main

# Create deployment branch (optional)
git checkout -b deploy/prod

# Make final checks
npm run build
npm audit
npm test

# Commit and push
git add .
git commit -m "Ready for production"
git push origin deploy/prod

# Create pull request or merge to main
```

## 📱 Environment Variables Checklist

### Frontend (.env.production)
```
REACT_APP_BACKEND_URL=               # ← Required
REACT_APP_ENV=production             # ← Required
GENERATE_SOURCEMAP=false             # ← Recommended
REACT_APP_ENABLE_LOGGING=false       # ← Optional
```

### Backend (.env.production)
```
NODE_ENV=production                  # ← Required
MONGO_URI=                           # ← Required
FRONTEND_URL=                        # ← Required
PORT=                                # ← Usually 3000 or 5000
```

## 💾 Backup & Restore

### Create Local Backup
```bash
# Backup database
mongodump --uri "mongodb+srv://..." --out=./backup

# Backup code
git clone --bare . ../backup.git

# Backup entire directory
tar -czf backup-$(date +%Y%m%d).gz .
```

### Restore from Backup
```bash
# Restore database
mongorestore --uri "mongodb+srv://..." ./backup

# Restore from Git backup
git clone ../backup.git
```

## 🔔 Deployment Monitoring

### Check Render Deployment Status
```bash
# Via browser:
# 1. Visit https://dashboard.render.com
# 2. Select your service
# 3. View logs in real-time
```

### View Application Logs
```bash
# Docker logs (local testing)
docker logs <container_id> -f      # Follow logs

# Render logs (production)
# Dashboard → Logs tab
```

### Monitor Performance
```bash
# Local
npm run preview                    # Test prod build
# Open DevTools → Performance tab

# Production
# Use Render analytics
# Or integrate: Sentry, DataDog, New Relic
```

## ✅ Pre-Deployment Checklist (Automated)

```bash
# Auto-check everything
./scripts/render-precheck.sh       # Runs all checks:
                                   # ✅ .renderignore exists
                                   # ✅ Dockerfile.render exists
                                   # ✅ render.yaml configured
                                   # ✅ Project size OK
                                   # ✅ Git status clean
                                   # ✅ Node version correct
```

## 📖 When You Need Help

| Question | Answer In |
|----------|-----------|
| How do I deploy? | `docs/RENDER_DEPLOYMENT_QUICK_START.md` |
| Why is it so big? | `docs/RENDER_SIZE_OPTIMIZATION.md` |
| What changed? | `docs/PROJECT_STRUCTURE.md` |
| Is it ready? | `scripts/render-precheck.sh` |
| What's in /docs? | `docs/PROJECT_STRUCTURE.md` |
| How to optimize more? | `docs/PERFORMANCE_GUIDE.md` |
| Docker help? | `docs/DOCKER_DEPLOYMENT.md` |
| Before production? | `docs/PRODUCTION_CHECKLIST.md` |

## 🎯 Most Used Commands (Quick Access)

```bash
# Check if ready to deploy
./scripts/render-precheck.sh

# Clean up locally
./scripts/cleanup-render.sh

# Test build locally
npm run build && npm run preview

# Deploy to Render
git add . && git commit -m "Deploy" && git push

# Check size
du -sh .

# Analyze bundle
npm run build:analyze

# Update dependencies
npm update && npm audit fix

# View help
cat docs/PROJECT_COMPLETE.md
```

## 📞 Support Quick Links

- Render Docs: https://render.com/docs
- Node.js: https://nodejs.org
- React: https://react.dev
- Express: https://expressjs.com
- MongoDB: https://www.mongodb.com/docs

---

**💡 Tip**: Bookmark this file for quick reference!

**Saved as**: Project root / Available in terminal
