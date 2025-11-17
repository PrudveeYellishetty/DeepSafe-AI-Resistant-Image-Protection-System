#!/usr/bin/env python3
"""
🛡️ QUICK OWNERSHIP PROOF - Simple Script to Protect Your Images

This is a simple, ready-to-use script for watermarking and registering your images
for ownership proof. No complex setup - just run it!

Usage:
    python QUICK_OWNERSHIP_PROOF.py my_image.jpg "My Name"
    
What it does:
    1. Watermarks your image invisibly
    2. Registers it in ownership database
    3. Generates a proof certificate
    4. All automatically!

Files created:
    - my_image_protected.jpg (watermarked version - share this)
    - ownership_database.json (keep this safe!)
    - ownership_certificate_*.json (proof of ownership)
"""

import sys
import os
from pathlib import Path
from datetime import datetime

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from watermark.apply_watermark import apply_full_watermarking
from ownership_proof import OwnershipProofSystem


def protect_image(image_path, owner_name, watermark_text=None):
    """
    Watermark and register an image for ownership proof.
    
    Args:
        image_path: Path to your original image
        owner_name: Your name (for registration)
        watermark_text: Optional custom watermark text
                       (defaults to "© {owner_name} - {year}")
    
    Returns:
        dict with paths and registration info
    """
    print("=" * 80)
    print("  🛡️  QUICK OWNERSHIP PROOF - Protecting Your Image")
    print("=" * 80)
    
    # Validate input
    if not os.path.exists(image_path):
        print(f"❌ ERROR: Image not found: {image_path}")
        return None
    
    # Generate watermark text
    if watermark_text is None:
        year = datetime.now().year
        watermark_text = f"© {owner_name} - {year}"
    
    print(f"\n📸 Original image: {image_path}")
    print(f"👤 Owner: {owner_name}")
    print(f"🔏 Watermark: {watermark_text}")
    
    # Create output paths
    input_file = Path(image_path)
    output_dir = project_root / "output" / "watermark"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    watermarked_path = output_dir / f"{input_file.stem}_protected{input_file.suffix}"
    
    print(f"\n⚙️  Step 1: Watermarking image...")
    print(f"   Output: {watermarked_path}")
    
    # Apply watermark
    try:
        success = apply_full_watermarking(
            input_path=str(image_path),
            output_path=str(watermarked_path),
            watermark_text=watermark_text,
            creator=owner_name,
            strength=15.0
        )
        
        if not success:
            print(f"❌ Watermarking failed")
            return None
            
        print(f"✅ Watermark embedded successfully!")
        
    except Exception as e:
        print(f"❌ Error watermarking: {e}")
        return None
    
    # Register in ownership database
    print(f"\n⚙️  Step 2: Registering in ownership database...")
    
    db_path = project_root / "ownership_database.json"
    proof_system = OwnershipProofSystem(str(db_path))
    
    try:
        registration_id = proof_system.register_watermarked_image(
            original_path=str(image_path),
            watermarked_path=str(watermarked_path),
            owner_name=owner_name,
            metadata={
                'watermark_text': watermark_text,
                'protected_date': datetime.now().isoformat(),
                'original_filename': input_file.name
            }
        )
        
        print(f"\n✅ Registered successfully!")
        print(f"   Registration ID: {registration_id}")
        
    except Exception as e:
        print(f"❌ Error registering: {e}")
        return None
    
    # Generate ownership certificate
    print(f"\n⚙️  Step 3: Generating ownership certificate...")
    
    cert_path = output_dir / f"ownership_certificate_{registration_id}.json"
    
    try:
        certificate = proof_system.generate_proof_certificate(
            registration_id=registration_id,
            output_path=str(cert_path)
        )
        
        print(f"✅ Certificate generated!")
        print(f"   Saved to: {cert_path}")
        
    except Exception as e:
        print(f"⚠️  Warning: Could not generate certificate: {e}")
        cert_path = None
    
    # Summary
    print("\n" + "=" * 80)
    print("  ✅ SUCCESS! Your Image is Protected")
    print("=" * 80)
    
    print(f"\n📦 FILES CREATED:")
    print(f"   Watermarked image:  {watermarked_path}")
    print(f"   Ownership database: {db_path}")
    if cert_path:
        print(f"   Proof certificate:  {cert_path}")
    
    print(f"\n🔒 KEEP THESE SAFE (DON'T SHARE):")
    print(f"   - {db_path}")
    if cert_path:
        print(f"   - {cert_path}")
    print(f"   - {image_path} (original)")
    
    print(f"\n📤 SHARE THIS PUBLICLY:")
    print(f"   - {watermarked_path} (protected version)")
    
    print(f"\n💡 TO VERIFY OWNERSHIP LATER:")
    print(f"   Use registration ID: {registration_id}")
    print(f"   Run: python verify_ownership.py <disputed_image.jpg>")
    
    print("\n" + "=" * 80)
    
    return {
        'success': True,
        'original_path': str(image_path),
        'watermarked_path': str(watermarked_path),
        'database_path': str(db_path),
        'certificate_path': str(cert_path) if cert_path else None,
        'registration_id': registration_id,
        'owner': owner_name,
        'watermark_text': watermark_text
    }


def verify_image(image_path, database_path=None):
    """
    Verify if an image is registered in ownership database.
    
    Args:
        image_path: Path to image to verify
        database_path: Path to database (defaults to ownership_database.json)
    """
    print("=" * 80)
    print("  🔍 OWNERSHIP VERIFICATION")
    print("=" * 80)
    
    if database_path is None:
        database_path = project_root / "ownership_database.json"
    
    if not os.path.exists(database_path):
        print(f"❌ Database not found: {database_path}")
        print(f"   No images have been registered yet.")
        return None
    
    proof_system = OwnershipProofSystem(str(database_path))
    result = proof_system.verify_ownership(image_path)
    
    return result


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print("=" * 80)
        print("  🛡️  QUICK OWNERSHIP PROOF - Usage Guide")
        print("=" * 80)
        print("\n📝 PROTECT AN IMAGE:")
        print("   python QUICK_OWNERSHIP_PROOF.py <image.jpg> \"Your Name\"")
        print("\n   Optional: Add custom watermark text")
        print("   python QUICK_OWNERSHIP_PROOF.py <image.jpg> \"Your Name\" \"Custom Text\"")
        print("\n🔍 VERIFY OWNERSHIP:")
        print("   python QUICK_OWNERSHIP_PROOF.py --verify <image.jpg>")
        print("\n📋 EXAMPLES:")
        print("   python QUICK_OWNERSHIP_PROOF.py photo.jpg \"John Doe\"")
        print("   python QUICK_OWNERSHIP_PROOF.py photo.jpg \"Jane Smith\" \"© 2025 JS Photography\"")
        print("   python QUICK_OWNERSHIP_PROOF.py --verify suspicious_photo.jpg")
        print("\n" + "=" * 80)
        return
    
    # Verify mode
    if sys.argv[1] == "--verify":
        if len(sys.argv) < 3:
            print("❌ Error: Please specify image to verify")
            print("   Usage: python QUICK_OWNERSHIP_PROOF.py --verify <image.jpg>")
            return
        
        verify_image(sys.argv[2])
        return
    
    # Protect mode
    image_path = sys.argv[1]
    
    if len(sys.argv) < 3:
        print("❌ Error: Please specify owner name")
        print("   Usage: python QUICK_OWNERSHIP_PROOF.py <image.jpg> \"Your Name\"")
        return
    
    owner_name = sys.argv[2]
    watermark_text = sys.argv[3] if len(sys.argv) > 3 else None
    
    result = protect_image(image_path, owner_name, watermark_text)
    
    if result and result['success']:
        print(f"\n✅ All done! Your image is now protected.")
    else:
        print(f"\n❌ Protection failed. Please check the errors above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
