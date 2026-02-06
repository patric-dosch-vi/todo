#!/usr/bin/env python3
"""Git commit and push script"""
import subprocess
import os

os.chdir('/Users/patric.dosch/projects/todo-api')

# Remove unnecessary files
try:
    os.remove('GIT_COMMIT_GUIDE.md')
    print("✓ Removed GIT_COMMIT_GUIDE.md")
except FileNotFoundError:
    print("- GIT_COMMIT_GUIDE.md already removed")

try:
    os.remove('REFACTORING_SUMMARY.md')
    print("✓ Removed REFACTORING_SUMMARY.md")
except FileNotFoundError:
    print("- REFACTORING_SUMMARY.md already removed")

# Git add
print("\n📦 Git add...")
subprocess.run(['git', 'add', '.'], check=True)
print("✓ All files staged")

# Git commit
print("\n💾 Git commit...")
commit_message = """Refactor: Implement Repository + Service Layer Pattern

Major architectural refactoring from monolithic structure to clean 3-layer architecture.

Architecture:
- Router Layer: HTTP Endpoints & Request Validation (routers/)
- Service Layer: Business Logic & Orchestration (services/)
- Repository Layer: Data Access & Database Queries (repositories/)
- Database: PostgreSQL with SQLAlchemy ORM

New Structure:
- routers/todo_router.py - REST endpoints with clean dependency injection
- services/todo_service.py - Business logic and data transformation
- repositories/todo_repository.py - CRUD operations and database queries
- exceptions.py - Custom exception classes

Refactored Files:
- main.py - Reduced from 70 to 38 lines
- README.md - Updated with new architecture
- ARCHITECTURE.md - Added detailed documentation

Key Improvements:
- Separation of Concerns - Each layer has single responsibility
- Testability - Each layer can be tested independently
- Maintainability - Clear structure makes debugging easier
- Reusability - Services and repositories are framework-agnostic
- Clean Code - Following Spring Boot best practices
- Modern Type Hints - Using Python 3.9+ syntax

Example Before vs After:
Before (main.py - 70 lines with DB logic in endpoints)
After (Router - clean endpoints delegating to service layer)

Inspired by: Spring Boot, Clean Architecture, DDD"""

subprocess.run(['git', 'commit', '-m', commit_message], check=True)
print("✓ Committed")

# Git push
print("\n🚀 Git push...")
subprocess.run(['git', 'push'], check=True)
print("✓ Pushed to GitHub")

print("\n" + "="*50)
print("🎉 SUCCESS! All changes committed and pushed!")
print("="*50)
print("\nView on GitHub:")
print("https://github.com/patric-dosch-vi/todo")
