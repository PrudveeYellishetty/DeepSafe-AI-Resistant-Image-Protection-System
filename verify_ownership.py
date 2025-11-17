#!/usr/bin/env python3
"""
🔍 VERIFY OWNERSHIP - Check if an image is registered in your database

Simple script to verify ownership of any image.

Usage:
    python verify_ownership.py image.jpg
    
    Or with custom database:
    python verify_ownership.py image.jpg --database my_database.json
"""

import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from ownership_proof import OwnershipProofSystem


def main():
    if len(sys.argv) < 2:
        print("=" * 80)
        print("  🔍 OWNERSHIP VERIFICATION - Usage")
        print("=" * 80)
        print("\n   python verify_ownership.py <image.jpg>")
        print("\n   Optional: Specify database")
        print("   python verify_ownership.py <image.jpg> --database <db.json>")
        print("\n" + "=" * 80)
        return
    
    image_path = sys.argv[1]
    
    # Check for custom database
    database_path = project_root / "ownership_database.json"
    if "--database" in sys.argv:
        db_index = sys.argv.index("--database")
        if len(sys.argv) > db_index + 1:
            database_path = Path(sys.argv[db_index + 1])
    
    print("=" * 80)
    print("  🔍 OWNERSHIP VERIFICATION")
    print("=" * 80)
    print(f"\n📸 Image: {image_path}")
    print(f"📁 Database: {database_path}")
    
    # Check if files exist
    if not os.path.exists(image_path):
        print(f"\n❌ ERROR: Image not found: {image_path}")
        return
    
    if not os.path.exists(database_path):
        print(f"\n❌ ERROR: Database not found: {database_path}")
        print(f"   No images have been registered yet.")
        print(f"   Register images using: python QUICK_OWNERSHIP_PROOF.py")
        return
    
    # Verify
    try:
        proof_system = OwnershipProofSystem(str(database_path))
        result = proof_system.verify_ownership(image_path)
        
        print("\n" + "=" * 80)
        if result['verified']:
            print("  ✅ OWNERSHIP VERIFIED!")
            print("=" * 80)
            print(f"\n   Owner: {result['owner']}")
            print(f"   Registration ID: {result['registration_id']}")
            
            if result['match_type'] == 'exact':
                print(f"   Match Type: Exact file match (100%)")
            else:
                print(f"   Match Type: Signature match")
                print(f"   Confidence: {result['confidence']:.1f}%")
        else:
            print("  ❌ NOT VERIFIED")
            print("=" * 80)
            print(f"\n   This image is not registered in the database.")
            
            if result.get('has_watermark_signal'):
                print(f"   ⚠️  Note: Image has watermark signal, but not from this database.")
        
        print("\n" + "=" * 80)
        
    except Exception as e:
        print(f"\n❌ ERROR: Verification failed: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
