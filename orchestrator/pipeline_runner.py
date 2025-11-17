"""
DeepSafe Pipeline Orchestrator
Master script that chains all protection stages.

This script coordinates the multi-environment protection pipeline:
1. Fawkes (identity protection)
2. Mist (adversarial confusion)
3. PhotoGuard (anti-editing)
4. C2PA metadata
5. Invisible watermark
"""

import os
import sys
import subprocess
import logging
import shutil
from pathlib import Path
from datetime import datetime
from typing import Tuple, Optional

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[PIPELINE] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)


class DeepSafePipeline:
    """Multi-stage AI protection pipeline orchestrator."""
    
    def __init__(self, temp_dir: str = None, output_dir: str = None):
        """
        Initialize pipeline.
        
        Args:
            temp_dir: Temporary directory for intermediate files
            output_dir: Output directory for final protected images
        """
        # Get project root
        self.project_root = Path(__file__).parent.parent.absolute()
        
        # Setup directories
        self.temp_dir = Path(temp_dir) if temp_dir else self.project_root / "temp"
        self.output_dir = Path(output_dir) if output_dir else self.project_root / "output"
        
        # Create directories
        self.temp_dir.mkdir(exist_ok=True, parents=True)
        self.output_dir.mkdir(exist_ok=True, parents=True)
        
        # Module paths
        self.pipeline_dir = self.project_root / "pipeline"
        self.watermark_dir = self.project_root / "watermark"
        
        logger.info(f"Project root: {self.project_root}")
        logger.info(f"Temp directory: {self.temp_dir}")
        logger.info(f"Output directory: {self.output_dir}")
    
    def run_conda_script(self, 
                        env_name: str, 
                        script_path: str, 
                        args: list) -> Tuple[bool, str]:
        """
        Run a Python script in a specific conda environment.
        
        Args:
            env_name: Conda environment name
            script_path: Path to Python script
            args: Command-line arguments
            
        Returns:
            Tuple of (success, output)
        """
        # Build command
        cmd = ["conda", "run", "-n", env_name, "python", script_path] + args
        
        logger.info(f"Running: {' '.join(cmd)}")
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300  # 5 minute timeout
            )
            
            # Log output
            if result.stdout:
                logger.info(result.stdout)
            
            if result.returncode == 0:
                return True, result.stdout
            else:
                logger.error(f"Error in {env_name}: {result.stderr}")
                return False, result.stderr
                
        except subprocess.TimeoutExpired:
            logger.error(f"Timeout running {script_path} in {env_name}")
            return False, "Timeout"
            
        except Exception as e:
            logger.error(f"Exception running {env_name}: {e}")
            return False, str(e)
    
    def run_python_script(self, script_path: str, args: list) -> Tuple[bool, str]:
        """
        Run a Python script in the current environment.
        
        Args:
            script_path: Path to Python script
            args: Command-line arguments
            
        Returns:
            Tuple of (success, output)
        """
        cmd = [sys.executable, script_path] + args
        
        logger.info(f"Running: {' '.join(cmd)}")
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=60
            )
            
            if result.stdout:
                logger.info(result.stdout)
            
            if result.returncode == 0:
                return True, result.stdout
            else:
                logger.error(f"Error: {result.stderr}")
                return False, result.stderr
                
        except Exception as e:
            logger.error(f"Exception: {e}")
            return False, str(e)
    
    def protect_image(self, 
                     input_path: str,
                     output_filename: Optional[str] = None,
                     enable_fawkes: bool = True,
                     enable_mist: bool = True,
                     enable_photoguard: bool = True,
                     enable_metadata: bool = True,
                     enable_watermark: bool = True) -> Optional[str]:
        """
        Run full protection pipeline on an image.
        
        Args:
            input_path: Input image path
            output_filename: Output filename (auto-generated if None)
            enable_fawkes: Enable Fawkes identity protection
            enable_mist: Enable Mist adversarial protection
            enable_photoguard: Enable PhotoGuard anti-editing
            enable_metadata: Enable C2PA metadata
            enable_watermark: Enable invisible watermark
            
        Returns:
            Path to final protected image, or None if failed
        """
        try:
            # Validate input
            input_path = Path(input_path).absolute()
            if not input_path.exists():
                logger.error(f"Input file not found: {input_path}")
                return None
            
            logger.info("=" * 70)
            logger.info("DEEPSAFE AI-RESISTANT IMAGE PROTECTION PIPELINE")
            logger.info("=" * 70)
            logger.info(f"Input: {input_path}")
            
            # Generate timestamp for intermediate files
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            base_name = input_path.stem
            
            # Track current file through pipeline
            current_file = input_path
            protection_methods = []
            
            # Stage 1: Fawkes (Identity Protection)
            if enable_fawkes:
                logger.info("\n" + "=" * 70)
                logger.info("STAGE 1/5: FAWKES IDENTITY PROTECTION")
                logger.info("=" * 70)
                
                fawkes_output = self.temp_dir / f"{base_name}_fawkes_{timestamp}.jpg"
                
                success, output = self.run_conda_script(
                    "fawkes",
                    str(self.pipeline_dir / "run_fawkes.py"),
                    [str(current_file), str(fawkes_output), "--mode", "mid"]  # Medium protection
                )
                
                if success:
                    current_file = fawkes_output
                    protection_methods.append("Fawkes")
                    logger.info("✓ Fawkes protection applied")
                else:
                    logger.warning("⚠ Fawkes failed - continuing with original")
            
            # Stage 2: Mist (Adversarial Protection)
            if enable_mist:
                logger.info("\n" + "=" * 70)
                logger.info("STAGE 2/5: MIST ADVERSARIAL PROTECTION")
                logger.info("=" * 70)
                
                mist_output = self.temp_dir / f"{base_name}_mist_{timestamp}.jpg"
                
                success, output = self.run_conda_script(
                    "mist",
                    str(self.pipeline_dir / "run_mist.py"),
                    [str(current_file), str(mist_output)]
                )
                
                if success:
                    current_file = mist_output
                    protection_methods.append("Mist")
                    logger.info("✓ Mist protection applied")
                else:
                    logger.warning("⚠ Mist failed - continuing without")
            
            # Stage 3: PhotoGuard (Anti-Editing Protection)
            if enable_photoguard:
                logger.info("\n" + "=" * 70)
                logger.info("STAGE 3/5: PHOTOGUARD ANTI-EDITING PROTECTION")
                logger.info("=" * 70)
                
                pg_output = self.temp_dir / f"{base_name}_photoguard_{timestamp}.jpg"
                
                success, output = self.run_conda_script(
                    "photoguard",
                    str(self.pipeline_dir / "run_photoguard.py"),
                    [str(current_file), str(pg_output)]
                )
                
                if success:
                    current_file = pg_output
                    protection_methods.append("PhotoGuard")
                    logger.info("✓ PhotoGuard protection applied")
                else:
                    logger.warning("⚠ PhotoGuard failed - continuing without")
            
            # Stage 4: C2PA Metadata
            if enable_metadata:
                logger.info("\n" + "=" * 70)
                logger.info("STAGE 4/5: C2PA METADATA EMBEDDING")
                logger.info("=" * 70)
                
                meta_output = self.temp_dir / f"{base_name}_metadata_{timestamp}.jpg"
                
                success, output = self.run_python_script(
                    str(self.watermark_dir / "c2pa_metadata.py"),
                    [str(current_file), str(meta_output), 
                     "--methods"] + protection_methods
                )
                
                if success:
                    current_file = meta_output
                    logger.info("✓ C2PA metadata embedded")
                else:
                    logger.warning("⚠ Metadata embedding failed - continuing without")
            
            # Stage 5: Invisible Watermark
            if enable_watermark:
                logger.info("\n" + "=" * 70)
                logger.info("STAGE 5/5: INVISIBLE WATERMARK")
                logger.info("=" * 70)
                
                watermark_output = self.temp_dir / f"{base_name}_watermarked_{timestamp}.jpg"
                
                success, output = self.run_python_script(
                    str(self.watermark_dir / "invisible_watermark.py"),
                    [str(current_file), str(watermark_output)]
                )
                
                if success:
                    current_file = watermark_output
                    protection_methods.append("Watermark")
                    logger.info("✓ Invisible watermark embedded")
                else:
                    logger.warning("⚠ Watermark failed - continuing without")
            
            # Final output
            if output_filename:
                final_output = self.output_dir / output_filename
            else:
                final_output = self.output_dir / f"{base_name}_protected_{timestamp}.jpg"
            
            # Copy final result
            shutil.copy2(current_file, final_output)
            
            # Summary
            logger.info("\n" + "=" * 70)
            logger.info("PIPELINE COMPLETE")
            logger.info("=" * 70)
            logger.info(f"Protection methods applied: {', '.join(protection_methods)}")
            logger.info(f"Final output: {final_output}")
            logger.info("=" * 70)
            
            return str(final_output)
            
        except Exception as e:
            logger.error(f"Pipeline failed: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def cleanup_temp(self):
        """Clean up temporary files."""
        try:
            for file in self.temp_dir.glob("*"):
                if file.is_file():
                    file.unlink()
            logger.info("Temporary files cleaned")
        except Exception as e:
            logger.warning(f"Cleanup failed: {e}")


def main():
    """Command-line interface for pipeline."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='DeepSafe AI-Resistant Image Protection Pipeline'
    )
    parser.add_argument(
        'input',
        type=str,
        help='Input image path'
    )
    parser.add_argument(
        '-o', '--output',
        type=str,
        help='Output filename (optional)'
    )
    parser.add_argument(
        '--skip-fawkes',
        action='store_true',
        help='Skip Fawkes identity protection'
    )
    parser.add_argument(
        '--skip-mist',
        action='store_true',
        help='Skip Mist adversarial protection'
    )
    parser.add_argument(
        '--skip-photoguard',
        action='store_true',
        help='Skip PhotoGuard anti-editing'
    )
    parser.add_argument(
        '--skip-metadata',
        action='store_true',
        help='Skip C2PA metadata'
    )
    parser.add_argument(
        '--skip-watermark',
        action='store_true',
        help='Skip invisible watermark'
    )
    parser.add_argument(
        '--cleanup',
        action='store_true',
        help='Clean up temporary files after completion'
    )
    
    args = parser.parse_args()
    
    # Initialize pipeline
    pipeline = DeepSafePipeline()
    
    # Run protection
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
        pipeline.cleanup_temp()
    
    if result:
        print(f"\n✓ Success! Protected image saved to: {result}")
        return 0
    else:
        print("\n✗ Pipeline failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
