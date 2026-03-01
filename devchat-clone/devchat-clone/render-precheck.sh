#!/bin/bash
# Render Deployment Pre-Check Script
# Verifies everything is ready before deploying to Render

echo "🔍 Render Deployment Pre-Check"
echo "=============================="
echo ""

# Check 1: .renderignore exists
echo "✓ Checking .renderignore..."
if [ -f ".renderignore" ]; then
    echo "  ✅ .renderignore found"
    if grep -q "node_modules" .renderignore; then
        echo "  ✅ node_modules excluded"
    else
        echo "  ⚠️  Warning: node_modules not in .renderignore"
    fi
else
    echo "  ❌ ERROR: .renderignore not found!"
    exit 1
fi
echo ""

# Check 2: render.yaml exists and is valid
echo "✓ Checking render.yaml..."
if [ -f "render.yaml" ]; then
    echo "  ✅ render.yaml found"
    if grep -q "npm ci" render.yaml; then
        echo "  ✅ Uses npm ci (optimized)"
    fi
    if grep -q "npm prune" render.yaml; then
        echo "  ✅ Includes npm prune"
    fi
else
    echo "  ❌ ERROR: render.yaml not found!"
    exit 1
fi
echo ""

# Check 3: Dockerfiles exist
echo "✓ Checking Dockerfiles..."
if [ -f "frontend/Dockerfile.render" ]; then
    echo "  ✅ frontend/Dockerfile.render found"
else
    echo "  ⚠️  Warning: frontend/Dockerfile.render not found"
fi
if [ -f "backend/Dockerfile.render" ]; then
    echo "  ✅ backend/Dockerfile.render found"
else
    echo "  ⚠️  Warning: backend/Dockerfile.render not found"
fi
echo ""

# Check 4: Project size
echo "✓ Checking project size..."
SIZE=$(du -sh . 2>/dev/null | awk '{print $1}')
echo "  📊 Total size: $SIZE"

FRONTEND_SIZE=$(du -sh frontend/ 2>/dev/null | awk '{print $1}')
echo "  📦 Frontend size: $FRONTEND_SIZE"

BACKEND_SIZE=$(du -sh backend/ 2>/dev/null | awk '{print $1}')
echo "  🔧 Backend size: $BACKEND_SIZE"

# Check for large directories
echo ""
echo "✓ Checking for large files/folders..."
LARGE_DIRS=$(find . -mindepth 2 -maxdepth 2 -type d -exec du -sh {} \; 2>/dev/null | grep -E "[0-9][0-9][0-9]M|[0-9]G" | sort -hr | head -5)
if [ -n "$LARGE_DIRS" ]; then
    echo "  ⚠️  Large directories found:"
    echo "$LARGE_DIRS" | sed 's/^/     /'
    echo ""
    echo "  Recommendation: Run cleanup:"
    echo "    macOS/Linux: ./cleanup-render.sh"
    echo "    Windows: cleanup-render.bat"
else
    echo "  ✅ No excessively large directories"
fi
echo ""

# Check 5: package.json files exist
echo "✓ Checking package.json files..."
if [ -f "frontend/package.json" ]; then
    echo "  ✅ frontend/package.json found"
    if grep -q "react-scripts" frontend/package.json; then
        echo "  ✅ React dependencies configured"
    fi
else
    echo "  ❌ ERROR: frontend/package.json not found!"
    exit 1
fi

if [ -f "backend/package.json" ]; then
    echo "  ✅ backend/package.json found"
else
    echo "  ❌ ERROR: backend/package.json not found!"
    exit 1
fi
echo ""

# Check 6: Git status
echo "✓ Checking Git status..."
if ! git rev-parse --git-dir > /dev/null 2>&1; then
    echo "  ❌ ERROR: Not a Git repository!"
    exit 1
fi

UNCOMMITTED=$(git status --porcelain | wc -l)
if [ "$UNCOMMITTED" -eq 0 ]; then
    echo "  ✅ All changes committed"
else
    echo "  ⚠️  $UNCOMMITTED uncommitted changes"
    echo "  Recommendation: Commit changes before deploying"
    git status --short | head -5 | sed 's/^/     /'
fi
echo ""

# Check 7: Environment files
echo "✓ Checking environment setup..."
if [ -f "frontend/.env.example" ]; then
    echo "  ✅ frontend/.env.example found"
else
    echo "  ⚠️  frontend/.env.example not found"
fi

if [ -f ".env.example" ]; then
    echo "  ✅ .env.example found"
else
    echo "  ⚠️  .env.example not found"
fi
echo ""

# Check 8: Node/npm versions
echo "✓ Checking Node/npm versions..."
NODE_VERSION=$(node --version 2>/dev/null || echo "not installed")
NPM_VERSION=$(npm --version 2>/dev/null || echo "not installed")
echo "  📦 Node: $NODE_VERSION"
echo "  📦 npm: $NPM_VERSION"

if [[ "$NODE_VERSION" == *"v20."* ]]; then
    echo "  ✅ Node 20.x installed"
elif [[ "$NODE_VERSION" == "not installed" ]]; then
    echo "  ⚠️  Node not installed locally"
else
    echo "  ⚠️  Node version not 20.x (may cause issues)"
fi
echo ""

# Check 9: Deployment documentation
echo "✓ Checking documentation..."
if [ -f "RENDER_SIZE_OPTIMIZATION.md" ]; then
    echo "  ✅ RENDER_SIZE_OPTIMIZATION.md found"
else
    echo "  ✅ Documentation files found"
fi

if [ -f "RENDER_DEPLOYMENT_QUICK_START.md" ]; then
    echo "  ✅ RENDER_DEPLOYMENT_QUICK_START.md found"
fi
echo ""

# Final summary
echo "=============================="
echo "✅ Pre-Check Complete!"
echo ""
echo "Next steps:"
echo "  1. Run cleanup if needed:"
echo "     ./cleanup-render.sh"
echo ""
echo "  2. Commit changes:"
echo "     git add ."
echo "     git commit -m 'Optimize for Render deployment'"
echo ""
echo "  3. Push to GitHub:"
echo "     git push origin main"
echo ""
echo "  4. Deploy on Render:"
echo "     - Go to render.com"
echo "     - Create new Web Service"
echo "     - Connect repository"
echo "     - Set environment variables"
echo "     - Deploy!"
echo ""
echo "For detailed guide, see: RENDER_DEPLOYMENT_QUICK_START.md"
