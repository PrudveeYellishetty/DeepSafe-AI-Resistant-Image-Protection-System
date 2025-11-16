"""
Watermarking Pipeline Wrapper
Applies invisible watermark and C2PA metadata as final protection layer.
"""

import os
import sys
import subprocess
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[PIPELINE] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)


def run_watermarking(
    input_path: str,
    output_path: str,
    watermark_text: str = "DeepSafe Protected",
    protection_methods: list = None,
    creator: str = "DeepSafe AI Protection System",
    strength: float = 10.0
) -> bool:
    """
    Run watermarking module.
    
    Args:
        input_path: Input image path
        output_path: Output image path
        watermark_text: Text to embed
        protection_methods: List of protections already applied
        creator: Creator name
        strength: Watermark strength
        
    Returns:
        Success status
    """
    try:
        # Get paths
        script_dir = Path(__file__).parent.parent / 'watermark'
        watermark_script = script_dir / 'apply_watermark.py'
        
        if not watermark_script.exists():
            logger.error(f"Watermark script not found: {watermark_script}")
            return False
        
        # Build command
        cmd = [
            sys.executable,
            str(watermark_script),
            input_path,
            output_path,
            '--text', watermark_text,
            '--strength', str(strength),
            '--creator', creator
        ]
        
        # Add protection methods if provided
        if protection_methods:
            cmd.extend(['--methods'] + protection_methods)
        
        logger.info(f"Running watermarking: {input_path} -> {output_path}")
        
        # Run watermarking
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True
        )
        
        # Print output
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(result.stderr, file=sys.stderr)
        
        if result.returncode == 0:
            logger.info("✓ Watermarking completed successfully")
            return True
        else:
            logger.error(f"Watermarking failed with exit code: {result.returncode}")
            return False
            
    except Exception as e:
        logger.error(f"Error running watermarking: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Command-line interface."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Pipeline wrapper for watermarking'
    )
    parser.add_argument('input', type=str, help='Input image path')
    parser.add_argument('output', type=str, help='Output image path')
    parser.add_argument('--text', type=str, default='DeepSafe Protected')
    parser.add_argument('--methods', type=str, nargs='*', default=[])
    parser.add_argument('--creator', type=str, default='DeepSafe AI Protection System')
    parser.add_argument('--strength', type=float, default=10.0)
    
    args = parser.parse_args()
    
    success = run_watermarking(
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
