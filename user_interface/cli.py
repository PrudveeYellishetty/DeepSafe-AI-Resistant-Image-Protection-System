"""
DeepSafe CLI - Command Line Interface
User-friendly interface for the AI-Resistant Image Protection System
"""

import sys
import os
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from orchestrator.pipeline_runner import DeepSafePipeline
import argparse
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(message)s'
)


def print_banner():
    """Print DeepSafe banner."""
    banner = """
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║                    🛡️  DEEPSAFE PROTECTION 🛡️                    ║
║                                                                  ║
║          AI-Resistant Image Protection System v1.0              ║
║                                                                  ║
║   Protect your photos from:                                     ║
║   • Deepfakes                                                   ║
║   • Face Recognition                                            ║
║   • AI Image Generation                                         ║
║   • Unauthorized Editing                                        ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
"""
    print(banner)


def print_help():
    """Print detailed help information."""
    help_text = """
USAGE:
    python cli.py <input_image> [options]

EXAMPLES:
    # Protect with all methods (recommended)
    python cli.py photo.jpg
    
    # Protect and specify output name
    python cli.py photo.jpg -o protected_photo.jpg
    
    # Skip specific protection methods
    python cli.py photo.jpg --skip-fawkes --skip-watermark
    
    # Batch process multiple images
    python cli.py *.jpg --cleanup

OPTIONS:
    -o, --output <name>      Output filename
    --skip-fawkes            Skip identity protection
    --skip-mist              Skip adversarial protection
    --skip-photoguard        Skip anti-editing protection
    --skip-metadata          Skip C2PA metadata
    --skip-watermark         Skip invisible watermark
    --cleanup                Clean temporary files after processing
    --help, -h               Show this help message

PROTECTION LAYERS:
    1. 🎭 Fawkes         - Identity cloaking (prevents face recognition)
    2. 🌫️  Mist           - Adversarial confusion (breaks AI models)
    3. 🛡️  PhotoGuard     - Anti-editing immunization
    4. 📝 C2PA Metadata  - Provenance tracking
    5. 🔒 Watermark      - Invisible ownership marker

SYSTEM REQUIREMENTS:
    • Windows 11 (or Windows 10)
    • NVIDIA GPU with CUDA 11.8+ (RTX 3050 or better)
    • 8GB+ RAM
    • Conda environments installed

SETUP:
    1. Run: cd environments
    2. Run: .\\setup_environments.bat
    3. Wait for all three environments to install
    4. Return here and protect your images!

For more information, see README.md
"""
    print(help_text)


def main():
    """Main CLI entry point."""
    # Check for help flag
    if len(sys.argv) == 1 or '--help' in sys.argv or '-h' in sys.argv:
        print_banner()
        print_help()
        return 0
    
    # Parse arguments
    parser = argparse.ArgumentParser(
        description='DeepSafe AI-Resistant Image Protection',
        add_help=False
    )
    parser.add_argument('input', type=str, help='Input image path')
    parser.add_argument('-o', '--output', type=str, help='Output filename')
    parser.add_argument('--skip-fawkes', action='store_true', 
                       help='Skip Fawkes identity protection')
    parser.add_argument('--skip-mist', action='store_true',
                       help='Skip Mist adversarial protection')
    parser.add_argument('--skip-photoguard', action='store_true',
                       help='Skip PhotoGuard anti-editing')
    parser.add_argument('--skip-metadata', action='store_true',
                       help='Skip C2PA metadata')
    parser.add_argument('--skip-watermark', action='store_true',
                       help='Skip invisible watermark')
    parser.add_argument('--cleanup', action='store_true',
                       help='Clean up temporary files')
    parser.add_argument('--help', '-h', action='store_true',
                       help='Show help')
    
    args = parser.parse_args()
    
    # Print banner
    print_banner()
    
    # Check if input file exists
    if not os.path.exists(args.input):
        print(f"❌ Error: Input file not found: {args.input}")
        return 1
    
    print(f"\n📸 Input image: {args.input}")
    print(f"\n🔧 Initializing protection pipeline...\n")
    
    # Show which protections are enabled
    protections = []
    if not args.skip_fawkes:
        protections.append("🎭 Fawkes (Identity)")
    if not args.skip_mist:
        protections.append("🌫️  Mist (Adversarial)")
    if not args.skip_photoguard:
        protections.append("🛡️  PhotoGuard (Anti-Edit)")
    if not args.skip_metadata:
        protections.append("📝 C2PA Metadata")
    if not args.skip_watermark:
        protections.append("🔒 Watermark")
    
    print("Enabled protections:")
    for p in protections:
        print(f"  ✓ {p}")
    print()
    
    # Initialize pipeline
    pipeline = DeepSafePipeline()
    
    # Run protection
    try:
        result = pipeline.protect_image(
            args.input,
            output_filename=args.output,
            enable_fawkes=not args.skip_fawkes,
            enable_mist=not args.skip_mist,
            enable_photoguard=not args.skip_photoguard,
            enable_metadata=not args.skip_metadata,
            enable_watermark=not args.skip_watermark
        )
        
        # Cleanup if requested
        if args.cleanup:
            print("\n🧹 Cleaning up temporary files...")
            pipeline.cleanup_temp()
        
        if result:
            print("\n" + "=" * 70)
            print("✅ SUCCESS!")
            print("=" * 70)
            print(f"🎉 Protected image saved to: {result}")
            print("\nYour image is now protected against:")
            print("  • Deepfake generation")
            print("  • Face recognition systems")
            print("  • AI-based editing and manipulation")
            print("  • Unauthorized AI training")
            print("=" * 70)
            return 0
        else:
            print("\n❌ Protection pipeline failed. Check logs above for details.")
            return 1
            
    except KeyboardInterrupt:
        print("\n\n⚠️  Operation cancelled by user")
        return 1
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
