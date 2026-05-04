#!/usr/bin/env python3
"""
Git Push Helper Script
Pushes the smart-product-hub project to GitHub
"""

import subprocess
import os
import sys

def run_command(cmd, description=""):
    """Run a command and handle errors"""
    print(f"\n{'='*60}")
    if description:
        print(f"📝 {description}")
    print(f"{'='*60}")
    print(f"Running: {cmd}\n")
    
    result = subprocess.run(cmd, shell=True)
    
    if result.returncode != 0:
        print(f"❌ Error executing: {cmd}")
        return False
    return True


def main():
    """Main push workflow"""
    
    print("""
╔══════════════════════════════════════════════════════════════╗
║     Smart Product Knowledge Hub - GitHub Push Script        ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    # Get inputs
    username = input("GitHub Username (e.g., karti479): ").strip()
    repo_name = input("Repository Name (e.g., smart-product-hub): ").strip()
    
    if not username or not repo_name:
        print("❌ Username and repository name required!")
        sys.exit(1)
    
    repo_url = f"https://github.com/{username}/{repo_name}.git"
    
    print(f"\n📦 Configuration:")
    print(f"   GitHub User: {username}")
    print(f"   Repository: {repo_name}")
    print(f"   URL: {repo_url}")
    
    # Check if git is available
    if not run_command("git --version", "Checking Git installation"):
        print("❌ Git is not installed or not in PATH")
        print("Install from: https://git-scm.com/downloads")
        sys.exit(1)
    
    # Initialize git
    run_command("git init", "Initialize Git repository")
    
    # Configure git
    run_command(
        'git config user.name "Product Manager"',
        "Configure Git user name"
    )
    run_command(
        'git config user.email "pm@example.com"',
        "Configure Git user email"
    )
    
    # Add files
    run_command("git add .", "Add all files to staging")
    
    # Commit
    run_command(
        '''git commit -m "Initial commit: Smart Product Knowledge Hub MVP

- RAG pipeline with LangChain and Claude AI
- FastAPI backend with 8 REST API endpoints
- React frontend with TypeScript
- MCP integration for Slack, Notion, Files
- Comprehensive documentation
- Production-ready code patterns"''',
        "Create initial commit"
    )
    
    # Set main branch
    run_command("git branch -M main", "Rename branch to main")
    
    # Add remote
    run_command(
        f"git remote add origin {repo_url}",
        "Add GitHub remote repository"
    )
    
    print("""
╔══════════════════════════════════════════════════════════════╗
║                    Next Steps                                ║
╚══════════════════════════════════════════════════════════════╝

⚠️  Before pushing, you need to:

1. Create the repository on GitHub:
   - Go to: https://github.com/new
   - Repository name: """ + repo_name + """
   - Description: AI-powered knowledge retrieval for PMs
   - Visibility: Public
   - DO NOT initialize with README
   - Click "Create repository"

2. Then come back and run:
   git push -u origin main

3. Verify on GitHub:
   https://github.com/""" + username + "/" + repo_name + """

📖 For help: See GITHUB_SETUP.md

🎉 Good luck with your portfolio project!
    """)


if __name__ == "__main__":
    main()
