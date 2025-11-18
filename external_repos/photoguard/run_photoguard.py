"""
PhotoGuard Anti-Editing Protection Module
Runs in: photoguard conda environment (Python 3.10)

This module applies adversarial perturbations to protect against
AI-based image editing, inpainting, and manipulation.
"""

import sys
import os
from pathlib import Path
import argparse
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[PHOTOGUARD] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)


def run_photoguard_protection(input_path: str, output_path: str, mode: str = 'medium') -> bool:
    """
    Apply PhotoGuard protection to prevent AI editing.
    
    Args:
        input_path: Path to input image
        output_path: Path to save protected image
        mode: Protection mode ('low', 'medium', 'high')
        
    Returns:
        bool: Success status
    """
    try:
        logger.info("Importing PhotoGuard library...")
        
        try:
            from photoguard import PhotoGuardPipeline, ProtectionConfig
        except ImportError as e:
            logger.error("PhotoGuard library not installed!")
            logger.error("Install with: conda activate photoguard && pip install -e .")
            return False
        
        from PIL import Image
        
        logger.info(f"Loading image: {input_path}")
        
        # Verify input exists
        if not os.path.exists(input_path):
            logger.error(f"Input file not found: {input_path}")
            return False
        
        # Load and verify image
        try:
            img = Image.open(input_path)
            img.verify()
            img = Image.open(input_path)  # Reload after verify
        except Exception as e:
            logger.error(f"Invalid image file: {e}")
            return False
        
        # Map mode to protection parameters
        mode_configs = {
            'low': {'epsilon': 4/255, 'iterations': 50, 'step_size': 1/255},
            'medium': {'epsilon': 8/255, 'iterations': 100, 'step_size': 2/255},
            'high': {'epsilon': 16/255, 'iterations': 150, 'step_size': 2/255},
            'maximum': {'epsilon': 24/255, 'iterations': 200, 'step_size': 3/255}
        }
        
        if mode not in mode_configs:
            logger.warning(f"Unknown mode '{mode}', using 'medium'")
            mode = 'medium'
        
        config_params = mode_configs[mode]
        
        logger.info(f"Initializing PhotoGuard protector (mode: {mode})")
        logger.info(f"  Epsilon: {config_params['epsilon']:.4f} ({config_params['epsilon']*255:.1f}/255)")
        logger.info(f"  Iterations: {config_params['iterations']}")
        logger.info(f"  Step Size: {config_params['step_size']:.4f}")
        
        # Check GPU availability
        use_gpu = is_gpu_available()
        logger.info(f"Using GPU: {use_gpu}")
        
        # Configure PhotoGuard
        config = ProtectionConfig(
            photoguard_enabled=True,
            epsilon=config_params['epsilon'],
            num_iterations=config_params['iterations'],
            step_size=config_params['step_size'],
            use_gpu=use_gpu,
            preserve_metadata=True,
            output_quality=95,
            # Disable other layers for now
            fawkes_enabled=False,
            mist_enabled=False,
            add_watermark=False,
            add_c2pa=False
        )
        
        # Create output directory if needed
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)
        
        logger.info("Creating protection pipeline...")
        pipeline = PhotoGuardPipeline(config=config)
        
        logger.info("Applying anti-editing protection...")
        logger.info("This may take a few minutes depending on image size and iterations...")
        
        # Apply protection
        pipeline.protect(input_path, output_path)
        
        # Verify output
        if os.path.exists(output_path):
            output_img = Image.open(output_path)
            logger.info(f"✓ Protected image saved: {output_path}")
            logger.info(f"  Size: {output_img.size}")
            logger.info(f"  Format: {output_img.format}")
            logger.info("✓ PhotoGuard protection applied successfully")
            return True
        else:
            logger.error("Output file was not created")
            return False
            
    except ImportError as e:
        logger.error(f"PhotoGuard not installed properly: {e}")
        logger.error("Install with: cd external_repos/photoguard && pip install -e .")
        return False
        
    except Exception as e:
        logger.error(f"Error during PhotoGuard protection: {e}")
        import traceback
        traceback.print_exc()
        return False


def is_gpu_available() -> bool:
    """Check if GPU is available for PyTorch."""
    try:
        import torch
        if torch.cuda.is_available():
            device_name = torch.cuda.get_device_name(0)
            logger.info(f"GPU detected: {device_name}")
            return True
        else:
            logger.info("No GPU detected - using CPU")
            return False
    except ImportError:
        logger.warning("PyTorch not found - using CPU")
        return False
    except Exception as e:
        logger.warning(f"GPU check failed: {e}")
        return False


def main():
    """Command-line interface for PhotoGuard protection."""
    parser = argparse.ArgumentParser(
        description='Apply PhotoGuard anti-editing protection to images'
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
        default='medium',
        choices=['low', 'medium', 'high', 'maximum'],
        help='Protection strength: low(4/255), medium(8/255), high(16/255), maximum(24/255)'
    )
    
    args = parser.parse_args()
    
    logger.info("=" * 60)
    logger.info("PHOTOGUARD ANTI-EDITING PROTECTION")
    logger.info("=" * 60)
    
    # Run protection
    success = run_photoguard_protection(args.input, args.output, args.mode)
    
    if success:
        logger.info("=" * 60)
        logger.info("PHOTOGUARD PROTECTION COMPLETE")
        logger.info("=" * 60)
        sys.exit(0)
    else:
        logger.error("PhotoGuard protection failed")
        sys.exit(1)


if __name__ == "__main__":
    main()
