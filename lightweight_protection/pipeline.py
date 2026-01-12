"""
Lightweight Protection Pipeline
Orchestrates all protection layers with optimized performance

Target: 3-8 seconds total processing time on CPU
"""

import cv2
import numpy as np
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import logging
import time

from .face_protection import AntiDeepfakeProtection
from .anti_edit import LightweightAntiEdit
from .enhanced_watermark import EnhancedWatermark

logging.basicConfig(
    level=logging.INFO,
    format='[%(name)s] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)


class LightweightPipeline:
    """
    Fast, CPU-efficient protection pipeline.
    
    No GPU required, no heavy dependencies.
    Single Python environment.
    """
    
    def __init__(
        self,
        face_strength: float = 0.04,
        edit_strength: float = 0.025,
        watermark_strength: float = 12.0
    ):
        """
        Initialize protection pipeline.
        
        Args:
            face_strength: Anti-deepfake protection strength (0.02-0.06)
            edit_strength: Anti-editing protection strength (0.01-0.04)
            watermark_strength: Watermark embedding strength (8-20)
        """
        self.face_protector = AntiDeepfakeProtection(strength=face_strength)
        self.edit_protector = LightweightAntiEdit(strength=edit_strength)
        self.watermarker = EnhancedWatermark(strength=watermark_strength)
        
        logger.info("=" * 70)
        logger.info("DeepSafe Lightweight Protection Pipeline v2.0")
        logger.info("CPU-Optimized Anti-Deepfake System")
        logger.info("=" * 70)
    
    def protect_image(
        self,
        input_path: str,
        output_path: str,
        owner_name: str,
        protection_layers: Optional[List[str]] = None,
        watermark_text: Optional[str] = None
    ) -> Dict:
        """
        Apply protection to image.
        
        Args:
            input_path: Path to input image
            output_path: Path to save protected image
            owner_name: Owner name for watermark
            protection_layers: List of protections to apply
                             Options: ["face", "edit", "watermark"]
                             Default: All layers
            watermark_text: Custom watermark text (optional)
        
        Returns:
            Dictionary with results and metadata
        """
        start_time = time.time()
        
        logger.info("=" * 70)
        logger.info("STARTING PROTECTION PIPELINE")
        logger.info("=" * 70)
        logger.info(f"Input: {input_path}")
        logger.info(f"Output: {output_path}")
        
        # Load image
        image = cv2.imread(input_path)
        if image is None:
            return {
                'success': False,
                'error': f'Failed to load image: {input_path}'
            }
        
        h, w = image.shape[:2]
        logger.info(f"Image size: {w}x{h}")
        
        # Default to all protections
        if protection_layers is None:
            protection_layers = ["face", "edit", "watermark"]
        
        logger.info(f"Protection layers: {', '.join(protection_layers)}")
        
        # Create output directory
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        
        # Track applied protections
        applied = []
        metadata = {}
        current_image = image.copy()
        
        # Step 1: Face Protection (Anti-Deepfake)
        if "face" in protection_layers:
            logger.info("\n" + "=" * 70)
            logger.info("STEP 1/3: Anti-Deepfake Face Protection")
            logger.info("=" * 70)
            
            step_start = time.time()
            try:
                protected, face_meta = self.face_protector.protect_image(current_image)
                current_image = protected
                applied.append("Anti-Deepfake")
                metadata['face_protection'] = face_meta
                
                step_time = time.time() - step_start
                logger.info(f"✓ Face protection complete ({step_time:.2f}s)")
                logger.info(f"  Faces detected: {face_meta.get('faces_detected', 0)}")
                
            except Exception as e:
                logger.error(f"✗ Face protection failed: {e}")
                metadata['face_protection'] = {'error': str(e)}
        else:
            logger.info("\nSTEP 1/3: Face Protection - SKIPPED")
        
        # Step 2: Anti-Editing Protection
        if "edit" in protection_layers:
            logger.info("\n" + "=" * 70)
            logger.info("STEP 2/3: Anti-Editing Protection")
            logger.info("=" * 70)
            
            step_start = time.time()
            try:
                protected, edit_meta = self.edit_protector.protect_image(current_image)
                current_image = protected
                applied.append("Anti-Edit")
                metadata['edit_protection'] = edit_meta
                
                step_time = time.time() - step_start
                logger.info(f"✓ Edit protection complete ({step_time:.2f}s)")
                logger.info(f"  Pattern used: {edit_meta.get('pattern_used', 'unknown')}")
                
            except Exception as e:
                logger.error(f"✗ Edit protection failed: {e}")
                metadata['edit_protection'] = {'error': str(e)}
        else:
            logger.info("\nSTEP 2/3: Edit Protection - SKIPPED")
        
        # Step 3: Watermark
        if "watermark" in protection_layers:
            logger.info("\n" + "=" * 70)
            logger.info("STEP 3/3: Multi-Layer Watermark")
            logger.info("=" * 70)
            
            step_start = time.time()
            try:
                if watermark_text is None:
                    year = datetime.now().year
                    watermark_text = f"© {owner_name} {year} - Protected by DeepSafe"
                
                protected, wm_meta = self.watermarker.embed_watermark(
                    current_image,
                    watermark_text
                )
                current_image = protected
                applied.append("Watermark")
                metadata['watermark'] = wm_meta
                
                step_time = time.time() - step_start
                logger.info(f"✓ Watermark complete ({step_time:.2f}s)")
                logger.info(f"  Text: {watermark_text[:50]}...")
                
            except Exception as e:
                logger.error(f"✗ Watermark failed: {e}")
                metadata['watermark'] = {'error': str(e)}
        else:
            logger.info("\nSTEP 3/3: Watermark - SKIPPED")
        
        # Save protected image
        success = cv2.imwrite(output_path, current_image)
        
        if not success:
            return {
                'success': False,
                'error': f'Failed to save image: {output_path}'
            }
        
        # Calculate quality metrics
        psnr = self._calculate_psnr(image, current_image)
        ssim = self._calculate_ssim(image, current_image)
        
        total_time = time.time() - start_time
        
        logger.info("\n" + "=" * 70)
        logger.info("PROTECTION COMPLETE!")
        logger.info("=" * 70)
        logger.info(f"✓ Protected image saved: {output_path}")
        logger.info(f"✓ Processing time: {total_time:.2f}s")
        logger.info(f"✓ Applied protections: {', '.join(applied)}")
        logger.info(f"✓ Quality - PSNR: {psnr:.2f}dB, SSIM: {ssim:.4f}")
        logger.info("=" * 70)
        
        return {
            'success': True,
            'output_path': output_path,
            'processing_time': total_time,
            'applied_protections': applied,
            'quality_metrics': {
                'psnr': psnr,
                'ssim': ssim
            },
            'metadata': metadata,
            'image_size': {'width': w, 'height': h}
        }
    
    def verify_watermark(self, image_path: str) -> Dict:
        """
        Verify if image has watermark.
        
        Args:
            image_path: Path to image
        
        Returns:
            Dictionary with verification results
        """
        logger.info(f"Verifying watermark in: {image_path}")
        
        image = cv2.imread(image_path)
        if image is None:
            return {
                'success': False,
                'error': 'Failed to load image'
            }
        
        found, text, details = self.watermarker.detect_watermark(image)
        
        logger.info(f"Watermark found: {found}")
        if found and text:
            logger.info(f"Text: {text}")
        
        return {
            'success': True,
            'watermark_found': found,
            'watermark_text': text,
            'detection_details': details
        }
    
    def batch_protect(
        self,
        input_dir: str,
        output_dir: str,
        owner_name: str,
        protection_layers: Optional[List[str]] = None
    ) -> Dict:
        """
        Protect multiple images in directory.
        
        Args:
            input_dir: Directory with input images
            output_dir: Directory for protected images
            owner_name: Owner name
            protection_layers: Protection layers to apply
        
        Returns:
            Dictionary with batch results
        """
        input_path = Path(input_dir)
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        # Find images
        image_exts = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']
        images = []
        for ext in image_exts:
            images.extend(input_path.glob(f'*{ext}'))
            images.extend(input_path.glob(f'*{ext.upper()}'))
        
        logger.info(f"Found {len(images)} images to protect")
        
        results = []
        start_time = time.time()
        
        for idx, img_path in enumerate(images, 1):
            logger.info(f"\n[{idx}/{len(images)}] Processing: {img_path.name}")
            
            output_file = output_path / f"protected_{img_path.name}"
            
            result = self.protect_image(
                str(img_path),
                str(output_file),
                owner_name,
                protection_layers
            )
            
            results.append({
                'input': str(img_path),
                'output': str(output_file),
                'result': result
            })
        
        total_time = time.time() - start_time
        successful = sum(1 for r in results if r['result'].get('success'))
        
        logger.info("\n" + "=" * 70)
        logger.info("BATCH PROTECTION COMPLETE")
        logger.info(f"✓ Processed: {len(images)} images")
        logger.info(f"✓ Successful: {successful}")
        logger.info(f"✓ Failed: {len(images) - successful}")
        logger.info(f"✓ Total time: {total_time:.2f}s")
        logger.info(f"✓ Avg time: {total_time / len(images):.2f}s/image")
        logger.info("=" * 70)
        
        return {
            'total_images': len(images),
            'successful': successful,
            'failed': len(images) - successful,
            'total_time': total_time,
            'avg_time_per_image': total_time / len(images) if images else 0,
            'results': results
        }
    
    def _calculate_psnr(self, original: np.ndarray, protected: np.ndarray) -> float:
        """Calculate Peak Signal-to-Noise Ratio."""
        try:
            mse = np.mean((original.astype(float) - protected.astype(float)) ** 2)
            if mse == 0:
                return float('inf')
            
            max_pixel = 255.0
            psnr = 20 * np.log10(max_pixel / np.sqrt(mse))
            return float(psnr)
        except:
            return 0.0
    
    def _calculate_ssim(self, original: np.ndarray, protected: np.ndarray) -> float:
        """Calculate Structural Similarity Index (simplified)."""
        try:
            # Convert to grayscale
            orig_gray = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY).astype(float)
            prot_gray = cv2.cvtColor(protected, cv2.COLOR_BGR2GRAY).astype(float)
            
            # Calculate means
            mu1 = cv2.GaussianBlur(orig_gray, (11, 11), 1.5)
            mu2 = cv2.GaussianBlur(prot_gray, (11, 11), 1.5)
            
            mu1_sq = mu1 ** 2
            mu2_sq = mu2 ** 2
            mu1_mu2 = mu1 * mu2
            
            # Calculate variances and covariance
            sigma1_sq = cv2.GaussianBlur(orig_gray ** 2, (11, 11), 1.5) - mu1_sq
            sigma2_sq = cv2.GaussianBlur(prot_gray ** 2, (11, 11), 1.5) - mu2_sq
            sigma12 = cv2.GaussianBlur(orig_gray * prot_gray, (11, 11), 1.5) - mu1_mu2
            
            # SSIM formula
            C1 = (0.01 * 255) ** 2
            C2 = (0.03 * 255) ** 2
            
            ssim_map = ((2 * mu1_mu2 + C1) * (2 * sigma12 + C2)) / \
                       ((mu1_sq + mu2_sq + C1) * (sigma1_sq + sigma2_sq + C2))
            
            return float(ssim_map.mean())
        except:
            return 0.0
