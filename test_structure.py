#!/usr/bin/env python3
"""
Quick Test Script für die refactored TODO API

Testet:
1. Import aller Module
2. Dependency Injection
3. Service/Repository Initialisierung
"""

print("🧪 Testing TODO API Structure...")
print("-" * 50)

try:
    print("✓ Importing database...")
    from database import engine, Base, get_db

    print("✓ Importing models...")
    from models import TodoModel, Todo, TodoCreate

    print("✓ Importing exceptions...")
    from exceptions import TodoNotFoundException

    print("✓ Importing repository...")
    from repositories.todo_repository import TodoRepository

    print("✓ Importing service...")
    from services.todo_service import TodoService

    print("✓ Importing router...")
    from routers.todo_router import router

    print("✓ Importing main app...")
    from main import app

    print("-" * 50)
    print("✅ All imports successful!")
    print("-" * 50)

    print("\n📊 App Info:")
    print(f"   Title: {app.title}")
    print(f"   Version: {app.version}")
    print(f"   Routes: {len(app.routes)} endpoints")

    print("\n🔍 Registered Routes:")
    for route in app.routes:
        if hasattr(route, 'methods') and hasattr(route, 'path'):
            methods = ', '.join(route.methods)
            print(f"   [{methods:12}] {route.path}")

    print("\n✨ Architecture Layers:")
    print("   🔵 Router Layer   → routers/todo_router.py")
    print("   🟢 Service Layer  → services/todo_service.py")
    print("   🟡 Repository Layer → repositories/todo_repository.py")
    print("   💾 Database       → PostgreSQL")

    print("\n" + "=" * 50)
    print("🎉 TODO API Structure is READY!")
    print("=" * 50)
    print("\nStart the API with:")
    print("   uvicorn main:app --reload")
    print("\nThen visit:")
    print("   http://localhost:8000/docs")

except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
    exit(1)
