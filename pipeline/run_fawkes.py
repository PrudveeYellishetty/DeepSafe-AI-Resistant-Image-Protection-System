"""
Fawkes Identity Protection Module - Pipeline Wrapper
Runs in: fawkes conda environment (Python 3.8)

This is a wrapper that calls the actual Fawkes implementation
in external_repos/fawkes/run_fawkes.py
"""

import sys
import os
from pathlib import Path
import subprocess
import argparse
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[FAWKES-PIPELINE] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)


def run_fawkes_protection(input_path: str, output_path: str, mode: str = 'high') -> bool:
    """
    Wrapper that calls the actual Fawkes implementation.
    
    Args:
        input_path: Path to input image
        output_path: Path to save protected image
        mode: Protection mode ('low', 'mid', 'high', 'ultra')
        
    Returns:
        bool: Success status
    """
    try:
        # Get project root directory
        project_root = Path(__file__).parent.parent
        fawkes_script = project_root / "external_repos" / "fawkes" / "run_fawkes.py"
        
        if not fawkes_script.exists():
            logger.error(f"Fawkes script not found: {fawkes_script}")
            return False
        
        logger.info(f"Calling Fawkes implementation: {fawkes_script}")
        logger.info(f"Input: {input_path}")
        logger.info(f"Output: {output_path}")
        logger.info(f"Mode: {mode}")
        
        # Call the actual Fawkes implementation
        cmd = [
            'conda', 'run', '-n', 'fawkes',
            'python', str(fawkes_script),
            input_path,
            output_path,
            '--mode', mode
        ]
        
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
            logger.info("✓ Fawkes protection completed successfully")
            return True
        else:
            logger.error(f"Fawkes protection failed with exit code: {result.returncode}")
            return False
            
    except Exception as e:
        logger.error(f"Error calling Fawkes: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Command-line interface for Fawkes protection."""
    parser = argparse.ArgumentParser(
        description='Apply Fawkes identity protection to images'
    )
    parser.add_argument(
        'input',
        type=str,
        help='Input image path'
    )
    parser.add_argument(
        'output',
        type=str,
        help='Output image path'
    )
    parser.add_argument(
        '--mode',
        type=str,
        default='high',
        choices=['low', 'mid', 'high', 'ultra'],
        help='Protection strength (default: high)'
    )
    
    args = parser.parse_args()
    
    logger.info("=" * 60)
    logger.info("FAWKES IDENTITY PROTECTION")
    logger.info("=" * 60)
    
    # Run protection
    success = run_fawkes_protection(args.input, args.output, args.mode)
    
    if success:
        logger.info("=" * 60)
        logger.info("FAWKES PROTECTION COMPLETE")
        logger.info("=" * 60)
        sys.exit(0)
    else:
        logger.error("Fawkes protection failed")
        sys.exit(1)


if __name__ == "__main__":
    main()
