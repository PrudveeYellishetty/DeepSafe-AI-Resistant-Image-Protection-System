"""
DeepSafe Protection Pipeline
Complete image protection orchestrator with multi-layer protection.

Supports:
- Fawkes (Face Cloaking) - conda env: fawkes
- PhotoGuard (Anti-Editing) - conda env: photoguard  
- C2PA Metadata
- Invisible Watermark

GPU-accelerated where available.
"""

import os
import sys
import subprocess
import shutil
import logging
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import json
import numpy as np
from PIL import Image

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from watermark.apply_watermark import apply_full_watermarking

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[PIPELINE] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)


class ProtectionPipeline:
    """
    Orchestrates multi-layer image protection.
    
    Protection layers:
    1. Fawkes - Face cloaking (requires conda env: fawkes)
    2. PhotoGuard - Anti-editing protection (requires conda env: photoguard)
    3. C2PA Metadata - Provenance tracking
    4. Invisible Watermark - Ownership proof
    """
    
    def __init__(self, temp_dir: Optional[str] = None):
        """
        Initialize pipeline.
        
        Args:
            temp_dir: Temporary directory for intermediate files
        """
        self.project_root = Path(__file__).parent.parent
        self.temp_dir = Path(temp_dir) if temp_dir else self.project_root / "temp" / "pipeline"
        self.temp_dir.mkdir(parents=True, exist_ok=True)
        
        # Conda environment names
        self.fawkes_env = "fawkes"
        self.photoguard_env = "photoguard"
        
        # Module paths - use external repos directly
        self.fawkes_script = self.project_root / "pipeline" / "run_fawkes.py"
        self.photoguard_script = self.project_root / "external_repos" / "photoguard" / "run_photoguard.py"

    def _write_progress(self, progress_file: Optional[str], data: Dict):
        """Write JSON progress to the given file path (best-effort)."""
        if not progress_file:
            return
        try:
            with open(progress_file, 'w') as f:
                json.dump(data, f)
        except Exception as e:
            logger.debug(f"Failed to write progress file {progress_file}: {e}")

    def _compute_psnr(self, img1_path: str, img2_path: str) -> Optional[float]:
        """Compute PSNR between two images. Returns None on error."""
        try:
            a = Image.open(img1_path).convert('RGB')
            b = Image.open(img2_path).convert('RGB')
            a = np.array(a).astype(np.float64)
            b = np.array(b).astype(np.float64)
            if a.shape != b.shape:
                # Resize b to a's size
                b = np.array(Image.fromarray(b.astype('uint8')).resize((a.shape[1], a.shape[0]))).astype(np.float64)
            mse = np.mean((a - b) ** 2)
            if mse == 0:
                return float('inf')
            PIXEL_MAX = 255.0
            psnr = 20 * np.log10(PIXEL_MAX / np.sqrt(mse))
            return float(psnr)
        except Exception as e:
            logger.debug(f"PSNR compute failed: {e}")
            return None
        
    def protect_image(
        self,
        input_path: str,
        output_path: str,
        owner_name: str,
        protection_levels: List[str],
        fawkes_mode: str = "high",
        photoguard_mode: str = "high",
        watermark_text: Optional[str] = None,
        watermark_strength: float = 15.0
        ,
        progress_file: Optional[str] = None,
    ) -> Dict:
        """
        Apply selected protection layers to image.
        
        Args:
            input_path: Input image path
            output_path: Final output path
            owner_name: Owner name for metadata
            protection_levels: List of protections to apply
                             Options: ["fawkes", "photoguard", "watermark"]
            fawkes_mode: Fawkes protection level ("low", "mid", "high")
            photoguard_mode: PhotoGuard protection level ("low", "high")
            watermark_text: Custom watermark text (optional)
            watermark_strength: Watermark strength (5-20)
            
        Returns:
            Result dictionary with status and metadata
        """
        logger.info("=" * 80)
        logger.info("DEEPSAFE PROTECTION PIPELINE - STARTING")
        logger.info("=" * 80)
        
        start_time = datetime.now()
        
        # Validate input
        if not os.path.exists(input_path):
            return {
                'success': False,
                'error': f'Input file not found: {input_path}'
            }
        
        # Create output directory
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        
        # Track applied protections
        applied_protections = []
        current_image = input_path
        # Initialize progress file
        progress_data = {
            'status': 'starting',
            'stage': 'init',
            'progress': 0,
            'psnr': None,
            'applied_protections': applied_protections,
            'started_at': start_time.isoformat()
        }
        self._write_progress(progress_file, progress_data)
        
        try:
            # Step 1: Fawkes (Face Cloaking)
            if "fawkes" in protection_levels:
                logger.info("\n📍 STEP 1/3: Applying Fawkes Face Cloaking...")
                # Update progress
                progress_data.update({'stage': 'fawkes', 'progress': 5, 'status': 'running'})
                self._write_progress(progress_file, progress_data)
                result = self._apply_fawkes(
                    current_image, 
                    fawkes_mode
                )
                if result:
                    current_image = result
                    applied_protections.append("Fawkes")
                    # Compute PSNR vs original and write progress
                    psnr = self._compute_psnr(input_path, current_image)
                    progress_data.update({'psnr': psnr, 'progress': 30, 'applied_protections': applied_protections})
                    self._write_progress(progress_file, progress_data)
                    logger.info("✓ Fawkes protection applied")
                else:
                    logger.warning("⚠ Fawkes failed, continuing with original image")
            else:
                logger.info("\n📍 STEP 1/3: Fawkes - SKIPPED (not selected)")
            
            # Step 2: PhotoGuard (Anti-Editing)
            if "photoguard" in protection_levels:
                logger.info("\n📍 STEP 2/3: Applying PhotoGuard Anti-Editing...")
                progress_data.update({'stage': 'photoguard', 'progress': 40, 'status': 'running'})
                self._write_progress(progress_file, progress_data)
                result = self._apply_photoguard(
                    current_image,
                    photoguard_mode
                )
                if result:
                    current_image = result
                    applied_protections.append("PhotoGuard")
                    # Compute PSNR vs original and write progress
                    psnr = self._compute_psnr(input_path, current_image)
                    progress_data.update({'psnr': psnr, 'progress': 75, 'applied_protections': applied_protections})
                    self._write_progress(progress_file, progress_data)
                    logger.info("✓ PhotoGuard protection applied")
                else:
                    logger.warning("⚠ PhotoGuard failed, continuing with current image")
            else:
                logger.info("\n📍 STEP 2/3: PhotoGuard - SKIPPED (not selected)")
            
            # Step 3: Watermark + C2PA (Always applied for ownership)
            if "watermark" in protection_levels or len(protection_levels) == 0:
                logger.info("\n📍 STEP 3/3: Applying Watermark + C2PA Metadata...")
                progress_data.update({'stage': 'watermark', 'progress': 80, 'status': 'running'})
                self._write_progress(progress_file, progress_data)
                
                if watermark_text is None:
                    year = datetime.now().year
                    watermark_text = f"© {owner_name} - {year}"
                
                success = apply_full_watermarking(
                    input_path=current_image,
                    output_path=output_path,
                    watermark_text=watermark_text,
                    protection_methods=applied_protections,
                    creator=owner_name,
                    strength=watermark_strength
                )
                
                if success:
                    applied_protections.append("Watermark")
                    applied_protections.append("C2PA")
                    # Final progress update
                    psnr = self._compute_psnr(input_path, output_path) if Path(output_path).exists() else None
                    progress_data.update({
                        'psnr': psnr,
                        'progress': 100,
                        'applied_protections': applied_protections,
                        'status': 'completed',
                        'completed_at': datetime.now().isoformat()
                    })
                    self._write_progress(progress_file, progress_data)
                    logger.info("✓ Watermark + C2PA applied")
                else:
                    logger.error("✗ Watermark failed")
                    return {
                        'success': False,
                        'error': 'Watermark application failed'
                    }
            else:
                # If no watermark requested, just copy the file
                shutil.copy2(current_image, output_path)
                logger.info("\n📍 STEP 3/3: Watermark - SKIPPED (not selected)")
            
            # Calculate processing time
            end_time = datetime.now()
            processing_time = (end_time - start_time).total_seconds()
            
            # Success!
            logger.info("\n" + "=" * 80)
            logger.info("✅ PROTECTION COMPLETE!")
            logger.info("=" * 80)
            logger.info(f"Protected image: {output_path}")
            logger.info(f"Protections applied: {', '.join(applied_protections)}")
            logger.info(f"Processing time: {processing_time:.2f}s")
            logger.info("=" * 80)
            
            return {
                'success': True,
                'output_path': output_path,
                'applied_protections': applied_protections,
                'processing_time': processing_time,
                'metadata': {
                    'owner': owner_name,
                    'watermark_text': watermark_text,
                    'protected_at': end_time.isoformat(),
                    'fawkes_mode': fawkes_mode if "fawkes" in protection_levels else None,
                    'photoguard_mode': photoguard_mode if "photoguard" in protection_levels else None
                }
            }
            
        except Exception as e:
            logger.error(f"Pipeline error: {e}")
            import traceback
            traceback.print_exc()
            return {
                'success': False,
                'error': str(e)
            }
        finally:
            # Cleanup temp files (keep only final output)
            self._cleanup_temp_files()
    
    def _apply_fawkes(self, input_path: str, mode: str = "high") -> Optional[str]:
        """Apply Fawkes face cloaking."""
        try:
            temp_output = self.temp_dir / f"fawkes_{Path(input_path).name}"
            
            # Run Fawkes in its conda environment
            cmd = [
                "conda", "run", "-n", self.fawkes_env,
                "python", str(self.fawkes_script),
                input_path,
                str(temp_output),
                "--mode", mode
            ]
            
            logger.info(f"Running Fawkes ({mode} mode)...")
            # Don't capture output - let it stream in real-time to avoid buffering issues
            result = subprocess.run(
                cmd,
                timeout=1800  # 30 min timeout for large images
            )
            
            if result.returncode == 0 and temp_output.exists():
                return str(temp_output)
            else:
                logger.error(f"Fawkes failed with exit code: {result.returncode}")
                return None
                
        except subprocess.TimeoutExpired:
            logger.error(f"Fawkes timed out after 1800 seconds")
            return None
        except Exception as e:
            logger.error(f"Fawkes error: {e}")
            return None
    
    def _apply_photoguard(self, input_path: str, mode: str = "high") -> Optional[str]:
        """Apply PhotoGuard anti-editing protection."""
        try:
            temp_output = self.temp_dir / f"photoguard_{Path(input_path).name}"
            
            # Run PhotoGuard in its conda environment
            cmd = [
                "conda", "run", "-n", self.photoguard_env,
                "python", str(self.photoguard_script),
                input_path,
                str(temp_output),
                "--mode", mode
            ]
            
            logger.info(f"Running PhotoGuard ({mode} mode)...")
            # Don't capture output - let it stream in real-time to avoid buffering issues
            result = subprocess.run(
                cmd,
                timeout=1800  # 30 min timeout for large images
            )
            
            if result.returncode == 0 and temp_output.exists():
                return str(temp_output)
            else:
                logger.error(f"PhotoGuard failed with exit code: {result.returncode}")
                return None
                
        except subprocess.TimeoutExpired:
            logger.error(f"PhotoGuard timed out after 1800 seconds")
            return None
        except Exception as e:
            logger.error(f"PhotoGuard error: {e}")
            return None
    
    def _cleanup_temp_files(self):
        """Clean up temporary files."""
        try:
            for file in self.temp_dir.glob("*"):
                if file.is_file():
                    file.unlink()
        except Exception as e:
            logger.warning(f"Cleanup warning: {e}")


def main():
    """Command-line interface."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='DeepSafe Protection Pipeline - Multi-layer image protection',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Full protection (all layers)
  python protection_pipeline.py input.jpg output.jpg "John Doe" --all
  
  # Face cloaking only
  python protection_pipeline.py input.jpg output.jpg "John Doe" --fawkes
  
  # PhotoGuard + Watermark
  python protection_pipeline.py input.jpg output.jpg "John Doe" --photoguard --watermark
  
  # Custom modes
  python protection_pipeline.py input.jpg output.jpg "John Doe" --all \\
      --fawkes-mode high --photoguard-mode high --watermark-strength 15
        """
    )
    
    parser.add_argument('input', type=str, help='Input image path')
    parser.add_argument('output', type=str, help='Output image path')
    parser.add_argument('owner', type=str, help='Owner name')
    
    # Protection selection
    parser.add_argument('--all', action='store_true', 
                       help='Apply all protections (Fawkes + PhotoGuard + Watermark)')
    parser.add_argument('--fawkes', action='store_true',
                       help='Apply Fawkes face cloaking')
    parser.add_argument('--photoguard', action='store_true',
                       help='Apply PhotoGuard anti-editing')
    parser.add_argument('--watermark', action='store_true',
                       help='Apply watermark + C2PA (default if nothing selected)')
    
    # Mode options
    parser.add_argument('--fawkes-mode', type=str, default='high',
                       choices=['low', 'mid', 'high'],
                       help='Fawkes protection level (default: high)')
    parser.add_argument('--photoguard-mode', type=str, default='high',
                       choices=['low', 'high'],
                       help='PhotoGuard protection level (default: high)')
    parser.add_argument('--watermark-strength', type=float, default=15.0,
                       help='Watermark strength 5-20 (default: 15)')
    parser.add_argument('--watermark-text', type=str, default=None,
                       help='Custom watermark text (default: © Owner - Year)')
    
    args = parser.parse_args()
    
    # Determine protection levels
    protection_levels = []
    if args.all:
        protection_levels = ["fawkes", "photoguard", "watermark"]
    else:
        if args.fawkes:
            protection_levels.append("fawkes")
        if args.photoguard:
            protection_levels.append("photoguard")
        if args.watermark:
            protection_levels.append("watermark")
        
        # Default to watermark if nothing selected
        if not protection_levels:
            protection_levels = ["watermark"]
    
    # Run pipeline
    pipeline = ProtectionPipeline()
    result = pipeline.protect_image(
        input_path=args.input,
        output_path=args.output,
        owner_name=args.owner,
        protection_levels=protection_levels,
        fawkes_mode=args.fawkes_mode,
        photoguard_mode=args.photoguard_mode,
        watermark_text=args.watermark_text,
        watermark_strength=args.watermark_strength
    )
    
    if result['success']:
        print(f"\n✅ SUCCESS!")
        print(f"Protected image: {result['output_path']}")
        sys.exit(0)
    else:
        print(f"\n❌ FAILED: {result.get('error', 'Unknown error')}")
        sys.exit(1)


if __name__ == "__main__":
    main()
