"""Test-Script für Datenbankverbindung"""
from database import engine, Base
from models import TodoModel
from sqlalchemy import text
print("🔍 Testing database connection...")
try:
    # Test Connection
    with engine.connect() as conn:
        result = conn.execute(text("SELECT version();"))
        version = result.fetchone()
        print(f"✓ PostgreSQL connected: {version[0][:50]}...")
    # Create tables
    Base.metadata.create_all(bind=engine)
    print("✓ Tables created successfully")
    # Check if todos table exists
    with engine.connect() as conn:
        result = conn.execute(text("SELECT COUNT(*) FROM todos;"))
        count = result.fetchone()[0]
        print(f"✓ Todos table exists with {count} rows")
    print("\n🎉 Database setup successful!")
except Exception as e:
    print(f"❌ Error: {e}")
    exit(1)
