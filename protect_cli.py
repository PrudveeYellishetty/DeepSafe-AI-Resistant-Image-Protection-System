#!/usr/bin/env python3
"""
DeepSafe Lightweight Protection - Command Line Interface

Quick protection against deepfakes and AI manipulation.
No GPU required!

Usage:
    python protect_cli.py input.jpg output.jpg --owner "Your Name"
    python protect_cli.py input.jpg output.jpg --owner "Your Name" --layers face watermark
    python protect_cli.py --batch input_folder/ output_folder/ --owner "Your Name"
"""

import sys
import argparse
from pathlib import Path

# Add lightweight_protection to path
sys.path.insert(0, str(Path(__file__).parent))

from lightweight_protection import LightweightPipeline


def main():
    parser = argparse.ArgumentParser(
        description='DeepSafe Lightweight Protection - Anti-Deepfake Image Protection',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Protect single image (all layers)
  python protect_cli.py photo.jpg protected.jpg --owner "John Doe"
  
  # Protect with only face protection
  python protect_cli.py photo.jpg protected.jpg --owner "John" --layers face
  
  # Protect multiple images
  python protect_cli.py --batch input_folder/ output_folder/ --owner "John Doe"
  
  # Verify watermark
  python protect_cli.py --verify protected.jpg

Protection Layers:
  face      - Anti-deepfake face protection (prevents face swapping)
  edit      - Anti-editing protection (prevents AI manipulation)
  watermark - Invisible ownership watermark
        """
    )
    
    # Input/output
    parser.add_argument(
        'input',
        nargs='?',
        help='Input image file or directory (for batch mode)'
    )
    parser.add_argument(
        'output',
        nargs='?',
        help='Output image file or directory (for batch mode)'
    )
    
    # Options
    parser.add_argument(
        '--owner',
        type=str,
        help='Owner name for watermark (required for protection)'
    )
    
    parser.add_argument(
        '--layers',
        nargs='+',
        choices=['face', 'edit', 'watermark'],
        default=None,
        help='Protection layers to apply (default: all)'
    )
    
    parser.add_argument(
        '--batch',
        action='store_true',
        help='Batch mode - process entire directory'
    )
    
    parser.add_argument(
        '--verify',
        action='store_true',
        help='Verify watermark in image'
    )
    
    # Strength parameters
    parser.add_argument(
        '--face-strength',
        type=float,
        default=0.04,
        help='Face protection strength (0.02-0.06, default: 0.04)'
    )
    
    parser.add_argument(
        '--edit-strength',
        type=float,
        default=0.025,
        help='Edit protection strength (0.01-0.04, default: 0.025)'
    )
    
    parser.add_argument(
        '--watermark-strength',
        type=float,
        default=12.0,
        help='Watermark strength (8-20, default: 12)'
    )
    
    parser.add_argument(
        '--watermark-text',
        type=str,
        help='Custom watermark text (optional)'
    )
    
    args = parser.parse_args()
    
    # Initialize pipeline
    pipeline = LightweightPipeline(
        face_strength=args.face_strength,
        edit_strength=args.edit_strength,
        watermark_strength=args.watermark_strength
    )
    
    # Verify mode
    if args.verify:
        if not args.input:
            print("Error: Input image required for verification")
            return 1
        
        result = pipeline.verify_watermark(args.input)
        
        if result['success']:
            if result['watermark_found']:
                print(f"\n✓ Watermark FOUND")
                print(f"  Text: {result['watermark_text']}")
            else:
                print("\n✗ No watermark detected")
        else:
            print(f"\n✗ Error: {result['error']}")
        
        return 0
    
    # Protection mode - validate arguments
    if not args.input or not args.output:
        print("Error: Input and output paths required")
        parser.print_help()
        return 1
    
    if not args.owner:
        print("Error: --owner required for protection")
        parser.print_help()
        return 1
    
    # Batch mode
    if args.batch:
        result = pipeline.batch_protect(
            args.input,
            args.output,
            args.owner,
            args.layers
        )
        
        if result['successful'] > 0:
            print(f"\n✓ Successfully protected {result['successful']}/{result['total_images']} images")
            print(f"  Total time: {result['total_time']:.2f}s")
            print(f"  Average: {result['avg_time_per_image']:.2f}s per image")
            return 0
        else:
            print(f"\n✗ Failed to protect images")
            return 1
    
    # Single image mode
    else:
        result = pipeline.protect_image(
            args.input,
            args.output,
            args.owner,
            args.layers,
            args.watermark_text
        )
        
        if result['success']:
            print(f"\n✓ Image protected successfully!")
            print(f"  Output: {result['output_path']}")
            print(f"  Time: {result['processing_time']:.2f}s")
            print(f"  Layers: {', '.join(result['applied_protections'])}")
            print(f"  Quality: PSNR={result['quality_metrics']['psnr']:.2f}dB, "
                  f"SSIM={result['quality_metrics']['ssim']:.4f}")
            return 0
        else:
            print(f"\n✗ Error: {result['error']}")
            return 1


if __name__ == '__main__':
    sys.exit(main())
