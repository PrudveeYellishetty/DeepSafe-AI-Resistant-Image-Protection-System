"""
Image Verification Module
Detect watermarks, protection layers, and potential deepfakes
"""

import cv2
import numpy as np
from pathlib import Path
from typing import Dict, Tuple
import logging

logger = logging.getLogger(__name__)


class ImageVerifier:
    """
    Verify image protection and detect potential manipulation.
    """
    
    def __init__(self):
        """Initialize image verifier."""
        logger.info("Image Verifier initialized")
    
    def verify_image(self, image_path: str) -> Dict:
        """
        Comprehensive image verification.
        
        Checks:
        - Watermark presence
        - Protection signatures
        - Image quality metrics
        - Potential manipulation indicators
        
        Args:
            image_path: Path to image file
        
        Returns:
            Dictionary with verification results
        """
        logger.info(f"Verifying image: {image_path}")
        
        image = cv2.imread(image_path)
        if image is None:
            return {
                'success': False,
                'error': 'Failed to load image'
            }
        
        results = {
            'success': True,
            'file_info': self._get_file_info(image_path, image),
            'watermark_detection': self._detect_watermark_signatures(image),
            'protection_indicators': self._detect_protection_indicators(image),
            'quality_metrics': self._analyze_quality_metrics(image),
            'manipulation_indicators': self._detect_manipulation_indicators(image)
        }
        
        # Overall assessment
        results['is_protected'] = self._assess_protection(results)
        results['confidence_score'] = self._calculate_confidence(results)
        
        return results
    
    def _get_file_info(self, path: str, image: np.ndarray) -> Dict:
        """Get basic file and image information."""
        file_path = Path(path)
        h, w = image.shape[:2]
        
        return {
            'filename': file_path.name,
            'file_size': int(file_path.stat().st_size),
            'dimensions': {'width': int(w), 'height': int(h)},
            'channels': int(image.shape[2] if len(image.shape) == 3 else 1),
            'format': str(file_path.suffix.lower())
        }
    
    def _detect_watermark_signatures(self, image: np.ndarray) -> Dict:
        """
        Detect watermark signatures in the image.
        Checks DCT, LSB, and edge-based patterns.
        """
        results = {
            'dct_patterns': False,
            'lsb_patterns': False,
            'edge_patterns': False,
            'watermark_text': None,
            'confidence': 0.0
        }
        
        try:
            # Check DCT coefficients for patterns
            dct_detected, dct_conf = self._check_dct_patterns(image)
            results['dct_patterns'] = bool(dct_detected)
            
            # Check LSB patterns
            lsb_detected, lsb_conf = self._check_lsb_patterns(image)
            results['lsb_patterns'] = bool(lsb_detected)
            
            # Check edge modifications
            edge_detected, edge_conf = self._check_edge_patterns(image)
            results['edge_patterns'] = bool(edge_detected)
            
            # Overall confidence
            results['confidence'] = float(max(dct_conf, lsb_conf, edge_conf))
            
            if results['confidence'] > 0.5:
                results['watermark_text'] = 'Protected by DeepSafe'
        
        except Exception as e:
            logger.error(f"Error detecting watermark: {e}")
        
        return results
    
    def _detect_protection_indicators(self, image: np.ndarray) -> Dict:
        """
        Detect indicators of protection layers.
        """
        indicators = {
            'frequency_anomalies': False,
            'pixel_patterns': False,
            'statistical_anomalies': False,
            'confidence': 0.0
        }
        
        try:
            # Check for frequency domain anomalies
            indicators['frequency_anomalies'] = bool(self._check_frequency_anomalies(image))
            
            # Check for pixel-level patterns
            indicators['pixel_patterns'] = bool(self._check_pixel_patterns(image))
            
            # Statistical analysis
            indicators['statistical_anomalies'] = bool(self._check_statistical_anomalies(image))
            
            # Calculate confidence based on detected indicators
            count = sum([
                indicators['frequency_anomalies'],
                indicators['pixel_patterns'],
                indicators['statistical_anomalies']
            ])
            indicators['confidence'] = float(count / 3)
        
        except Exception as e:
            logger.error(f"Error detecting protection: {e}")
        
        return indicators
    
    def _analyze_quality_metrics(self, image: np.ndarray) -> Dict:
        """
        Analyze image quality metrics.
        """
        metrics = {
            'noise_level': 0.0,
            'sharpness': 0.0,
            'color_distribution': 0.0,
            'compression_artifacts': 'None'
        }
        
        try:
            # Estimate noise level
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            laplacian = cv2.Laplacian(gray, cv2.CV_64F)
            metrics['noise_level'] = float(np.std(laplacian))
            
            # Estimate sharpness
            metrics['sharpness'] = float(cv2.Laplacian(gray, cv2.CV_64F).var())
            
            # Color distribution (simplified)
            metrics['color_distribution'] = float(np.std([
                np.mean(image[:, :, i]) for i in range(3)
            ]))
            
            # Detect compression artifacts
            if metrics['noise_level'] > 20:
                metrics['compression_artifacts'] = 'Significant'
            elif metrics['noise_level'] > 10:
                metrics['compression_artifacts'] = 'Moderate'
            else:
                metrics['compression_artifacts'] = 'Low'
        
        except Exception as e:
            logger.error(f"Error analyzing quality: {e}")
        
        return metrics
    
    def _detect_manipulation_indicators(self, image: np.ndarray) -> Dict:
        """
        Detect potential image manipulation indicators.
        Note: This is basic detection, not forensic-grade.
        """
        indicators = {
            'ela_check': 'Low',
            'noise_consistency': 'Consistent',
            'confidence': 0.0
        }
        
        try:
            # Error Level Analysis (simplified)
            ela_score = self._simple_ela_check(image)
            if ela_score > 0.7:
                indicators['ela_check'] = 'High - Suspicious'
            elif ela_score > 0.4:
                indicators['ela_check'] = 'Medium - Possible'
            else:
                indicators['ela_check'] = 'Low - Safe'
            
            # Check for inconsistent noise patterns
            if self._check_noise_consistency(image):
                indicators['noise_consistency'] = 'Inconsistent - Suspicious'
            else:
                indicators['noise_consistency'] = 'Consistent - Safe'
            
            # Calculate confidence
            suspect_count = 0
            if ela_score > 0.4:
                suspect_count += 1
            if 'Inconsistent' in indicators['noise_consistency']:
                suspect_count += 1
            
            indicators['confidence'] = float(suspect_count / 2)
        
        except Exception as e:
            logger.error(f"Error detecting manipulation: {e}")
        
        return indicators
    
    def _check_dct_patterns(self, image: np.ndarray) -> Tuple[bool, float]:
        """Check for DCT watermark patterns."""
        try:
            blue = image[:, :, 0].astype(np.float32)
            dct = cv2.dct(blue)
            
            # Check for unusual patterns in mid-frequencies
            mid_freq = dct[8:256:4, 8:256:4]
            mean_val = np.mean(np.abs(mid_freq))
            std_val = np.std(mid_freq)
            
            # Watermarked images have higher variance in mid-frequencies
            if std_val > mean_val * 0.5:
                return True, 0.8
            return False, 0.2
        except:
            return False, 0.0
    
    def _check_lsb_patterns(self, image: np.ndarray) -> Tuple[bool, float]:
        """Check for LSB watermark patterns."""
        try:
            green = image[:, :, 1]
            lsb = green & 1
            
            # Check randomness of LSB
            lsb_ratio = np.mean(lsb)
            
            # Random LSB should be ~0.5, watermarked may deviate
            deviation = abs(lsb_ratio - 0.5)
            if deviation > 0.1:
                return True, 0.6
            return False, 0.3
        except:
            return False, 0.0
    
    def _check_edge_patterns(self, image: np.ndarray) -> Tuple[bool, float]:
        """Check for edge-based watermark patterns."""
        try:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            edges = cv2.Canny(gray, 50, 150)
            edge_ratio = np.sum(edges > 0) / edges.size
            
            # Watermarked images may have slightly more edge pixels
            if edge_ratio > 0.1:
                return True, 0.5
            return False, 0.2
        except:
            return False, 0.0
    
    def _check_frequency_anomalies(self, image: np.ndarray) -> bool:
        """Check for frequency domain anomalies (face protection indicator)."""
        try:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            f_transform = np.fft.fft2(gray)
            f_shift = np.fft.fftshift(f_transform)
            magnitude = np.abs(f_shift)
            
            # Check for unusual high-frequency content
            h, w = magnitude.shape
            high_freq = magnitude[h//4:3*h//4, w//4:3*w//4]
            high_freq_ratio = np.mean(high_freq) / np.mean(magnitude)
            
            return high_freq_ratio > 0.3
        except:
            return False
    
    def _check_pixel_patterns(self, image: np.ndarray) -> bool:
        """Check for pixel-level protection patterns."""
        try:
            # Check for small local variations
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY).astype(np.float32)
            diff = np.abs(np.diff(gray, axis=0))
            mean_diff = np.mean(diff)
            
            # Protected images have slightly higher local variations
            return mean_diff > 5.0
        except:
            return False
    
    def _check_statistical_anomalies(self, image: np.ndarray) -> bool:
        """Check for statistical anomalies."""
        try:
            # Check histogram for unusual patterns
            for channel in range(3):
                hist = cv2.calcHist([image], [channel], None, [256], [0, 256])
                hist = hist.flatten() / hist.sum()
                
                # Check for gaps or spikes
                if np.max(hist) > 0.1 or np.min(hist[10:-10]) < 0.0001:
                    return True
            return False
        except:
            return False
    
    def _simple_ela_check(self, image: np.ndarray) -> float:
        """
        Simplified Error Level Analysis.
        Returns score 0-1 indicating manipulation likelihood.
        """
        try:
            # Save and reload at different quality
            import tempfile
            with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as tmp:
                cv2.imwrite(tmp.name, image, [cv2.IMWRITE_JPEG_QUALITY, 90])
                reloaded = cv2.imread(tmp.name)
            
            # Calculate difference
            diff = cv2.absdiff(image, reloaded)
            mean_diff = np.mean(diff)
            
            # Normalize to 0-1 scale
            return min(mean_diff / 50.0, 1.0)
        except:
            return 0.0
    
    def _check_noise_consistency(self, image: np.ndarray) -> bool:
        """Check if noise is consistent across the image."""
        try:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # Divide into blocks
            h, w = gray.shape
            block_size = min(h, w) // 4
            noise_levels = []
            
            for i in range(0, h - block_size, block_size):
                for j in range(0, w - block_size, block_size):
                    block = gray[i:i+block_size, j:j+block_size]
                    laplacian = cv2.Laplacian(block, cv2.CV_64F)
                    noise_levels.append(np.std(laplacian))
            
            # Check variance of noise levels
            noise_variance = np.std(noise_levels)
            return noise_variance > np.mean(noise_levels) * 0.5
        except:
            return False
    
    def _assess_protection(self, results: Dict) -> bool:
        """
        Assess overall protection status.
        
        Returns True if image appears to be protected.
        """
        watermark = results['watermark_detection']
        protection = results['protection_indicators']
        
        # Check watermark
        has_watermark = (
            watermark.get('dct_patterns', False) or 
            watermark.get('lsb_patterns', False) or 
            watermark.get('edge_patterns', False)
        )
        
        # Check protection layers
        has_protection = (
            protection.get('frequency_anomalies', False) or
            protection.get('pixel_patterns', False)
        )
        
        return bool(has_watermark or has_protection)
    
    def _calculate_confidence(self, results: Dict) -> float:
        """
        Calculate overall confidence score (0-1).
        
        Higher score = more confident image is protected.
        """
        score = 0.0
        
        # Watermark detection (40% weight)
        watermark_conf = results['watermark_detection'].get('confidence', 0.0)
        score += float(watermark_conf) * 0.4
        
        # Protection indicators (30% weight)
        protection = results['protection_indicators']
        protection_conf = protection.get('confidence', 0.0)
        score += float(protection_conf) * 0.3
        
        # Quality metrics (30% weight)
        quality = results['quality_metrics']
        if quality.get('noise_level', 0) > 10.0:  # Protected images have higher noise
            score += 0.3
        
        return float(min(score, 1.0))
