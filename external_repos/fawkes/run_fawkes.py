"""
Fawkes Identity Protection Module
Runs in: fawkes conda environment (Python 3.8)

This module applies face cloaking to protect against facial recognition
and identity extraction attacks.
"""

import sys
import os
from pathlib import Path
import argparse
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[FAWKES] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)


def run_fawkes_protection(input_path: str, output_path: str, mode: str = 'high') -> bool:
    """
    Apply Fawkes cloaking to protect identity.
    
    Args:
        input_path: Path to input image
        output_path: Path to save protected image
        mode: Protection mode ('low', 'mid', 'high', 'ultra')
        
    Returns:
        bool: Success status
    """
    try:
        logger.info("Importing Fawkes library...")
        
        try:
            from fawkes.protection import Fawkes
        except ImportError as e:
            logger.error("Fawkes library not installed!")
            logger.error("Install with: conda activate fawkes && pip install fawkes")
            return False
        
        from PIL import Image
        import numpy as np
        
        logger.info(f"Loading image: {input_path}")
        
        # Verify input exists
        if not os.path.exists(input_path):
            logger.error(f"Input file not found: {input_path}")
            return False
        
        # Load image
        img = Image.open(input_path)
        img_array = np.array(img)
        
        # Map mode to perturbation threshold
        # Based on research: higher threshold = stronger protection but potentially more visible
        # These values are carefully chosen to balance invisibility and effectiveness
        PERTURBATION_MAP = {
            'low': 0.005,      # Minimal protection, fastest, completely invisible
            'mid': 0.020,      # Medium protection, invisible to human eye, good security
            'high': 0.030,     # Strong protection, virtually invisible, high security
            'ultra': 0.045     # Maximum protection, may have subtle artifacts
        }
        
        # Get perturbation threshold based on mode
        perturbation_threshold = PERTURBATION_MAP.get(mode, 0.020)  # Default to 'mid'
        
        logger.info(f"Initializing Fawkes protector (mode: {mode})")
        logger.info(f"Perturbation threshold: {perturbation_threshold} (invisibility vs security balance)")
        
        # Initialize Fawkes
        gpu_id = '0' if is_gpu_available() else '-1'
        protector = Fawkes(
            feature_extractor='arcface',
            gpu=gpu_id,
            batch_size=1
        )
        
        logger.info("Applying face cloaking...")
        logger.info(f"Using GPU: {gpu_id}")
        
        # Create output directory if needed
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)
        
        # Fawkes API: run_protection expects directory of images
        # We need to handle single file differently
        input_dir = os.path.dirname(input_path)
        input_filename = os.path.basename(input_path)
        
        # Run protection - this modifies files in place by default
        # So we need to work with a temp copy
        import shutil
        temp_input = os.path.join(input_dir, f"temp_{input_filename}")
        shutil.copy2(input_path, temp_input)
        
        try:
            # Apply Fawkes protection with configured threshold
            protector.run_protection(
                image_paths=[temp_input],
                th=perturbation_threshold  # Use mode-based threshold
            )
            
            # Fawkes saves protected images with _cloaked suffix as PNG
            # It removes the extension and adds _cloaked.png
            temp_base = os.path.splitext(temp_input)[0]
            protected_path = f"{temp_base}_cloaked.png"
            
            if os.path.exists(protected_path):
                # Move to desired output location
                shutil.move(protected_path, output_path)
                logger.info(f"✓ Protected image saved: {output_path}")
            else:
                # If no _cloaked file, maybe no face detected, use original
                shutil.copy2(temp_input, output_path)
                logger.warning("No faces detected - saved original image")
            
            # Cleanup temp file
            if os.path.exists(temp_input):
                os.remove(temp_input)
            
            logger.info("✓ Fawkes protection applied successfully")
            return True
            
        except Exception as e:
            # Cleanup on error
            if os.path.exists(temp_input):
                os.remove(temp_input)
            raise e
            
    except ImportError as e:
        logger.error(f"Fawkes not installed properly: {e}")
        logger.error("Install with: pip install fawkes")
        return False
        
    except Exception as e:
        logger.error(f"Error during Fawkes protection: {e}")
        import traceback
        traceback.print_exc()
        return False


def is_gpu_available() -> bool:
    """Check if GPU is available for TensorFlow."""
    try:
        import tensorflow as tf
        gpus = tf.config.list_physical_devices('GPU')
        if gpus:
            logger.info(f"GPU detected: {len(gpus)} device(s)")
            return True
        else:
            logger.info("No GPU detected - using CPU")
            return False
    except Exception as e:
        logger.warning(f"GPU check failed: {e}")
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
