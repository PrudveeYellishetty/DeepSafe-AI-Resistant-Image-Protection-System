"""
DeepSafe - Database Initialization
Creates empty ownership database if it doesn't exist
"""

import json
import os
from pathlib import Path

def init_database():
    """Create empty ownership database"""
    db_path = Path("ownership_database.json")
    
    if db_path.exists():
        print(f"✅ Database already exists: {db_path}")
        try:
            with open(db_path, 'r') as f:
                data = json.load(f)
            print(f"   Contains {len(data)} entries")
        except:
            print("   Warning: Database file is corrupted, recreating...")
            db_path.unlink()
    
    if not db_path.exists():
        print(f"📝 Creating new database: {db_path}")
        with open(db_path, 'w') as f:
            json.dump({}, f, indent=2)
        print("✅ Database created successfully")

if __name__ == "__main__":
    print("\n" + "="*50)
    print("  DeepSafe - Database Initialization")
    print("="*50 + "\n")
    
    init_database()
    
    print("\n" + "="*50)
    print("  Ready to use!")
    print("="*50 + "\n")
