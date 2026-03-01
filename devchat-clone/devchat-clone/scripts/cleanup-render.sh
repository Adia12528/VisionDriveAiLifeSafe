#!/bin/bash
# Render Deployment Optimization Script
# Reduces project size before deployment

echo "🧹 Cleaning up for Render deployment..."

# Remove node_modules
echo "Removing node_modules..."
rm -rf node_modules frontend/node_modules backend/node_modules

# Remove build artifacts
echo "Removing build artifacts..."
rm -rf frontend/build backend/build dist coverage .next .turbo

# Remove Cache files
echo "Removing cache files..."
rm -rf .cache .parcel-cache .turbo npm-debug.log* yarn-debug.log* yarn-error.log*
rm -rf frontend/.cache frontend/.parcel-cache frontend/npm-debug.log*
rm -rf backend/.cache backend/npm-debug.log*

# Remove lock files (keeps package.json, regenerate at deploy)
echo "Removing lock files (will regenerate)..."
rm -f package-lock.json frontend/package-lock.json backend/package-lock.json

# Remove test/docs
echo "Removing test and documentation files..."
rm -rf coverage __tests__ cypress e2e docs examples

# Remove IDE/config files
echo "Removing IDE configuration files..."
rm -rf .vscode .idea .turbo .vercel .netlify

# Remove development files
echo "Removing development files..."
find . -name ".eslintcache" -delete
find . -name ".stylelintcache" -delete
find . -name "*.map" -delete

# Get size info
echo ""
echo "✅ Cleanup complete!"
echo ""
echo "📊 Project size:"
du -sh . 2>/dev/null | tail -1
echo ""
echo "📦 Frontend size:"
du -sh frontend/ 2>/dev/null
echo ""
echo "🔧 Backend size:"
du -sh backend/ 2>/dev/null
echo ""
echo "✨ Ready for Render deployment!"
