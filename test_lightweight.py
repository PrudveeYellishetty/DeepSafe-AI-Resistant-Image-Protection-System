#!/usr/bin/env python3
"""
Test Script for Lightweight Protection System

This script tests the protection system and generates a demo.
"""

import sys
import cv2
import numpy as np
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from lightweight_protection import LightweightPipeline


def create_test_image(width=800, height=600):
    """Create a simple test image with a face-like pattern."""
    img = np.ones((height, width, 3), dtype=np.uint8) * 200
    
    # Add gradient background
    for i in range(height):
        img[i, :] = img[i, :] * (0.7 + 0.3 * i / height)
    
    # Add some colored blocks
    cv2.rectangle(img, (100, 100), (300, 300), (150, 180, 220), -1)
    cv2.rectangle(img, (400, 200), (600, 400), (220, 180, 150), -1)
    
    # Add circle (face-like)
    cv2.circle(img, (width//2, height//2), 100, (180, 150, 120), -1)
    cv2.circle(img, (width//2 - 30, height//2 - 20), 15, (50, 50, 50), -1)  # Eye
    cv2.circle(img, (width//2 + 30, height//2 - 20), 15, (50, 50, 50), -1)  # Eye
    cv2.ellipse(img, (width//2, height//2 + 30), (40, 20), 0, 0, 180, (50, 50, 50), 2)  # Mouth
    
    # Add text
    cv2.putText(img, "Test Image", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 
                1, (50, 50, 50), 2)
    
    return img


def main():
    print("=" * 70)
    print("DeepSafe Lightweight Protection - Test Script")
    print("=" * 70)
    
    # Create test directory
    test_dir = Path(__file__).parent / "test_output"
    test_dir.mkdir(exist_ok=True)
    
    print(f"\nTest directory: {test_dir}")
    
    # Create test image
    print("\n1. Creating test image...")
    test_img = create_test_image()
    test_path = test_dir / "test_original.jpg"
    cv2.imwrite(str(test_path), test_img)
    print(f"   ✓ Test image created: {test_path}")
    
    # Initialize pipeline
    print("\n2. Initializing protection pipeline...")
    pipeline = LightweightPipeline(
        face_strength=0.04,
        edit_strength=0.025,
        watermark_strength=12.0
    )
    print("   ✓ Pipeline initialized")
    
    # Test 1: Full protection
    print("\n3. Testing full protection (all layers)...")
    output_full = test_dir / "test_protected_full.jpg"
    result = pipeline.protect_image(
        str(test_path),
        str(output_full),
        owner_name="Test User",
        protection_layers=["face", "edit", "watermark"],
        watermark_text="Test Watermark - DeepSafe v2.0"
    )
    
    if result['success']:
        print(f"   ✓ Full protection successful!")
        print(f"     Time: {result['processing_time']:.2f}s")
        print(f"     PSNR: {result['quality_metrics']['psnr']:.2f}dB")
        print(f"     SSIM: {result['quality_metrics']['ssim']:.4f}")
    else:
        print(f"   ✗ Failed: {result.get('error')}")
        return 1
    
    # Test 2: Face-only protection
    print("\n4. Testing face-only protection...")
    output_face = test_dir / "test_protected_face_only.jpg"
    result = pipeline.protect_image(
        str(test_path),
        str(output_face),
        owner_name="Test User",
        protection_layers=["face"]
    )
    
    if result['success']:
        print(f"   ✓ Face protection successful!")
        print(f"     Time: {result['processing_time']:.2f}s")
    else:
        print(f"   ✗ Failed: {result.get('error')}")
    
    # Test 3: Watermark verification
    print("\n5. Testing watermark verification...")
    verify_result = pipeline.verify_watermark(str(output_full))
    
    if verify_result['success']:
        print(f"   ✓ Verification complete")
        print(f"     Watermark found: {verify_result['watermark_found']}")
        if verify_result['watermark_found']:
            print(f"     Text: {verify_result['watermark_text']}")
    
    # Summary
    print("\n" + "=" * 70)
    print("TEST COMPLETE!")
    print("=" * 70)
    print(f"\nGenerated files in: {test_dir}/")
    print("  - test_original.jpg (original)")
    print("  - test_protected_full.jpg (full protection)")
    print("  - test_protected_face_only.jpg (face only)")
    print("\nNext steps:")
    print("  1. View the protected images")
    print("  2. Try with your own photos:")
    print("     python protect_cli.py your_photo.jpg protected.jpg --owner 'Your Name'")
    print("=" * 70)
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
