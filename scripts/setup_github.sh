#!/bin/bash

# Script to help set up GitHub repository and trigger pipeline

set -e

echo "🚀 GitHub Setup Helper"
echo "======================"
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install git first."
    exit 1
fi

# Check if already a git repo
if [ -d ".git" ]; then
    echo "✅ Git repository already initialized"
else
    echo "📦 Initializing Git repository..."
    git init
    echo "✅ Git repository initialized"
fi

# Check if remote exists
if git remote get-url origin &> /dev/null; then
    echo "✅ Remote 'origin' already configured:"
    git remote get-url origin
    echo ""
    read -p "Do you want to change the remote URL? (y/n) " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        read -p "Enter new GitHub repository URL: " NEW_URL
        git remote set-url origin "$NEW_URL"
        echo "✅ Remote URL updated"
    fi
else
    echo "📡 No remote configured yet."
    echo ""
    echo "To add a GitHub remote, run:"
    echo "  git remote add origin https://github.com/xianzechan/aise.git"
    echo ""
    read -p "Do you want to add a remote now? (y/n) " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        read -p "Enter GitHub repository URL: " REPO_URL
        git remote add origin "$REPO_URL"
        echo "✅ Remote added"
    fi
fi

echo ""
echo "📋 Current Git Status:"
echo "======================"
git status --short | head -10
echo ""

# Check if there are uncommitted changes
if ! git diff-index --quiet HEAD --; then
    echo "⚠️  You have uncommitted changes."
    read -p "Do you want to commit them now? (y/n) " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        read -p "Enter commit message (or press Enter for default): " COMMIT_MSG
        if [ -z "$COMMIT_MSG" ]; then
            COMMIT_MSG="Update: Trigger CI/CD pipeline"
        fi
        git add .
        git commit -m "$COMMIT_MSG"
        echo "✅ Changes committed"
    fi
fi

# Check current branch
CURRENT_BRANCH=$(git branch --show-current 2>/dev/null || echo "main")
echo "📍 Current branch: $CURRENT_BRANCH"

# Check if main branch exists
if [ "$CURRENT_BRANCH" != "main" ]; then
    echo "⚠️  You're not on 'main' branch. Pipeline triggers on 'main' and 'develop'."
    read -p "Do you want to switch to main branch? (y/n) " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        git checkout -b main 2>/dev/null || git checkout main
        echo "✅ Switched to main branch"
    fi
fi

echo ""
echo "🚀 Ready to Push!"
echo "=================="
echo ""
echo "To push to GitHub and trigger the pipeline, run:"
echo ""
echo "  git push -u origin $CURRENT_BRANCH"
echo ""
echo "Or if this is your first push:"
echo ""
echo "  git branch -M main  # Rename branch to main if needed"
echo "  git push -u origin main"
echo ""
echo "After pushing, go to GitHub → Your Repository → Actions tab"
echo "to see the pipeline running and take screenshots!"
echo ""
