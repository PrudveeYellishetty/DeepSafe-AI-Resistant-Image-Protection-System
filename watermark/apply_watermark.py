"""
Combined Watermark Module
Applies both invisible watermark and C2PA metadata to images.

This module combines:
1. Invisible DCT-based watermark for ownership tracking
2. C2PA metadata for authenticity and provenance
"""

import os
import sys
import logging
from pathlib import Path

# Add watermark directory to path
sys.path.insert(0, os.path.dirname(__file__))

from invisible_watermark import add_invisible_watermark
from c2pa_metadata import add_c2pa_metadata

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[WATERMARK] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)


def apply_full_watermarking(
    input_path: str,
    output_path: str,
    watermark_text: str = "DeepSafe Protected",
    protection_methods: list = None,
    creator: str = "DeepSafe AI Protection System",
    strength: float = 10.0
) -> bool:
    """
    Apply both invisible watermark and C2PA metadata.
    
    Args:
        input_path: Input image path
        output_path: Output image path
        watermark_text: Text to embed invisibly
        protection_methods: List of protection methods applied (e.g., ['Fawkes', 'PhotoGuard'])
        creator: Creator name for C2PA
        strength: Watermark strength (5-15)
        
    Returns:
        Success status
    """
    try:
        logger.info("=" * 60)
        logger.info("FULL WATERMARKING PIPELINE")
        logger.info("=" * 60)
        
        if protection_methods is None:
            protection_methods = []
        
        # Step 1: Apply invisible watermark
        logger.info("\nStep 1/2: Applying invisible watermark...")
        temp_path = output_path.replace('.jpg', '_temp.jpg').replace('.png', '_temp.png')
        
        success = add_invisible_watermark(
            input_path,
            temp_path,
            watermark_text,
            strength
        )
        
        if not success:
            logger.error("Failed to apply invisible watermark")
            return False
        
        # Step 2: Add C2PA metadata
        logger.info("\nStep 2/2: Adding C2PA metadata...")
        
        # Add 'Watermark' to protection methods
        full_methods = protection_methods + ['Watermark']
        
        success = add_c2pa_metadata(
            temp_path,
            output_path,
            full_methods,
            creator
        )
        
        if not success:
            logger.error("Failed to add C2PA metadata")
            # Still save the watermarked image even if metadata fails
            if os.path.exists(temp_path):
                os.replace(temp_path, output_path)
                logger.warning("⚠ Saved with watermark only (metadata failed)")
            return False
        
        # Clean up temp file
        if os.path.exists(temp_path):
            os.remove(temp_path)
        
        logger.info("\n" + "=" * 60)
        logger.info("✓ FULL WATERMARKING COMPLETE!")
        logger.info("=" * 60)
        logger.info(f"\nProtected image: {output_path}")
        
        # Show what was applied
        logger.info("\nProtections applied:")
        for method in full_methods:
            logger.info(f"  ✓ {method}")
        
        return True
        
    except Exception as e:
        logger.error(f"Error in watermarking pipeline: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Command-line interface for combined watermarking."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Apply invisible watermark and C2PA metadata to images'
    )
    parser.add_argument('input', type=str, help='Input image path')
    parser.add_argument('output', type=str, help='Output image path')
    parser.add_argument(
        '--text',
        type=str,
        default='DeepSafe Protected',
        help='Watermark text to embed'
    )
    parser.add_argument(
        '--methods',
        type=str,
        nargs='*',
        default=[],
        help='Protection methods already applied (e.g., Fawkes PhotoGuard)'
    )
    parser.add_argument(
        '--creator',
        type=str,
        default='DeepSafe AI Protection System',
        help='Creator name for C2PA metadata'
    )
    parser.add_argument(
        '--strength',
        type=float,
        default=10.0,
        help='Watermark strength (5-15, default: 10)'
    )
    
    args = parser.parse_args()
    
    success = apply_full_watermarking(
        args.input,
        args.output,
        args.text,
        args.methods,
        args.creator,
        args.strength
    )
    
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
