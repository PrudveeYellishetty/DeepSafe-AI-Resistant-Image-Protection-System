"""
Invisible Watermark Module
Embeds imperceptible watermarks for image tracking and ownership.

Uses DCT-based watermarking for robust, invisible marking.
"""

import os
import logging
import numpy as np
from PIL import Image
import cv2
import hashlib
import struct

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[WATERMARK] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)


class InvisibleWatermark:
    """DCT-based invisible watermark embedder with improved detection."""
    
    # Magic header to identify watermark (4 bytes = 32 bits)
    WATERMARK_MAGIC = b'DPSF'  # DeepSafe
    
    def __init__(self, strength: float = 15.0):  # Increased default strength
        """
        Initialize watermark embedder.
        
        Args:
            strength: Watermark strength (10-20 recommended, higher = more robust)
        """
        self.strength = strength
        logger.info(f"Watermark strength: {strength}")
    
    def embed_watermark(self, 
                       image: np.ndarray, 
                       watermark_text: str) -> np.ndarray:
        """
        Embed invisible watermark using DCT with error correction.
        
        Args:
            image: Input image as numpy array (BGR)
            watermark_text: Text to embed
            
        Returns:
            Watermarked image
        """
        # Convert text to binary
        watermark_bits = self._text_to_bits(watermark_text)
        
        # Add simple repetition code (3x) for error correction
        watermark_bits_ecc = watermark_bits * 3
        
        # Work on blue channel (least perceptible)
        blue_channel = image[:, :, 0].astype(np.float32)
        
        # Apply DCT
        dct = cv2.dct(blue_channel)
        
        # Embed watermark in mid-frequency coefficients
        h, w = dct.shape
        bit_index = 0
        
        # Use stronger embedding with quantization
        # Embed in 8x8 blocks with better spacing
        for i in range(8, min(h-8, 200), 4):  # Smaller step for more capacity
            for j in range(8, min(w-8, 200), 4):
                if bit_index >= len(watermark_bits_ecc):
                    break
                
                # Quantize DCT coefficient to embed bit more reliably
                current_val = dct[i, j]
                
                if watermark_bits_ecc[bit_index] == '1':
                    # Force to be positive and > threshold
                    new_val = abs(current_val) + self.strength
                else:
                    # Force to be negative or < threshold  
                    new_val = -abs(current_val) - self.strength
                
                dct[i, j] = new_val
                bit_index += 1
            
            if bit_index >= len(watermark_bits_ecc):
                break
        
        # Inverse DCT
        blue_watermarked = cv2.idct(dct)
        
        # Replace blue channel
        watermarked = image.copy()
        watermarked[:, :, 0] = np.clip(blue_watermarked, 0, 255).astype(np.uint8)
        
        logger.info(f"Embedded {len(watermark_bits)} bits ({bit_index} with ECC)")
        return watermarked
    
    def _text_to_bits(self, text: str) -> str:
        """Convert text to binary string with magic header and checksum."""
        # Add magic header (32 bits)
        magic_bits = ''.join(format(b, '08b') for b in self.WATERMARK_MAGIC)
        
        # Convert text to bits
        text_bits = ''.join(format(ord(c), '08b') for c in text)
        
        # Add simple checksum (8 bits)
        checksum = sum(ord(c) for c in text) % 256
        checksum_bits = format(checksum, '08b')
        
        # Combine: magic + text + checksum
        full_bits = magic_bits + text_bits + checksum_bits
        
        return full_bits[:500]  # Limit to 500 bits total
    
    def _bits_to_text(self, bits: str, verify_magic: bool = True) -> tuple:
        """
        Convert binary string back to text with verification.
        
        Returns:
            tuple: (text, is_valid, confidence)
        """
        try:
            if len(bits) < 40:  # Need at least magic + checksum
                return ("", False, 0.0)
            
            # Extract magic header (first 32 bits)
            magic_bits = bits[:32]
            magic_bytes = bytes([int(magic_bits[i:i+8], 2) for i in range(0, 32, 8)])
            
            # Verify magic header
            has_magic = (magic_bytes == self.WATERMARK_MAGIC)
            
            if verify_magic and not has_magic:
                return ("", False, 0.0)
            
            # Extract checksum (last 8 bits)
            checksum_bits = bits[-8:] if len(bits) >= 48 else '00000000'
            expected_checksum = int(checksum_bits, 2)
            
            # Extract text bits (between magic and checksum)
            text_bits = bits[32:-8] if len(bits) >= 48 else bits[32:]
            
            # Pad to multiple of 8
            while len(text_bits) % 8 != 0:
                text_bits += '0'
            
            # Convert to text
            chars = []
            actual_checksum = 0
            for i in range(0, len(text_bits), 8):
                byte = text_bits[i:i+8]
                if len(byte) == 8:
                    char_code = int(byte, 2)
                    # Only add printable characters
                    if 32 <= char_code <= 126:
                        chars.append(chr(char_code))
                        actual_checksum += char_code
                    elif char_code == 0:  # Null terminator
                        break
            
            text = ''.join(chars)
            actual_checksum = actual_checksum % 256
            
            # Verify checksum
            checksum_valid = (actual_checksum == expected_checksum)
            
            # Calculate confidence based on magic + checksum
            confidence = 0.0
            if has_magic:
                confidence += 0.7
            if checksum_valid:
                confidence += 0.3
            
            is_valid = has_magic and checksum_valid
            
            return (text, is_valid, confidence)
            
        except Exception as e:
            logger.warning(f"Error converting bits to text: {e}")
            return ("", False, 0.0)
    
    def detect_watermark(self, 
                        watermarked_image: np.ndarray,
                        original_image: np.ndarray = None,
                        expected_bits: int = 500) -> dict:
        """
        Detect and extract watermark from image with improved verification.
        
        Args:
            watermarked_image: Watermarked image (BGR)
            original_image: Original unwatermarked image (optional, for better accuracy)
            expected_bits: Expected number of watermark bits (before ECC)
            
        Returns:
            Dictionary with detection results
        """
        logger.info("Detecting watermark...")
        
        # Extract blue channel
        blue_channel = watermarked_image[:, :, 0].astype(np.float32)
        
        # Apply DCT
        dct = cv2.dct(blue_channel)
        
        # Extract bits from DCT coefficients
        h, w = dct.shape
        extracted_bits = []
        bit_positions = []
        
        # Expected bits with ECC (3x repetition)
        expected_bits_ecc = expected_bits * 3
        
        # Extract from same positions where we embedded
        for i in range(8, min(h-8, 200), 4):
            for j in range(8, min(w-8, 200), 4):
                if len(extracted_bits) >= expected_bits_ecc:
                    break
                
                if original_image is not None:
                    # With original: compare DCT values
                    orig_blue = original_image[:, :, 0].astype(np.float32)
                    orig_dct = cv2.dct(orig_blue)
                    
                    diff = dct[i, j] - orig_dct[i, j]
                    
                    # Positive difference = '1', negative = '0'
                    bit = '1' if diff > 0 else '0'
                    confidence = abs(diff)
                else:
                    # Without original: use sign-based detection
                    # Positive = '1', negative = '0'
                    val = dct[i, j]
                    bit = '1' if val > 0 else '0'
                    confidence = abs(val)
                
                extracted_bits.append(bit)
                bit_positions.append((i, j, confidence))
            
            if len(extracted_bits) >= expected_bits_ecc:
                break
        
        # Apply error correction (3x repetition code - majority voting)
        bit_string = ''.join(extracted_bits)
        
        if len(extracted_bits) >= expected_bits * 3:
            corrected_bits = []
            for i in range(expected_bits):
                try:
                    bits = [
                        extracted_bits[i] if i < len(extracted_bits) else '0',
                        extracted_bits[i + expected_bits] if i + expected_bits < len(extracted_bits) else '0',
                        extracted_bits[i + 2*expected_bits] if i + 2*expected_bits < len(extracted_bits) else '0'
                    ]
                    # Majority voting
                    corrected_bit = max(set(bits), key=bits.count)
                    corrected_bits.append(corrected_bit)
                except:
                    corrected_bits.append('0')
            
            corrected_string = ''.join(corrected_bits)
            extracted_text, is_valid, verification_confidence = self._bits_to_text(corrected_string, verify_magic=True)
        else:
            # Not enough bits for ECC, use raw
            extracted_text, is_valid, verification_confidence = self._bits_to_text(bit_string, verify_magic=True)
        
        # Calculate confidence metrics
        confidences = [pos[2] for pos in bit_positions]
        avg_confidence = np.mean(confidences) if confidences else 0
        
        # Improved detection logic:
        # 1. Must have valid magic header and checksum
        # 2. Confidence must be reasonable
        watermark_detected = is_valid and avg_confidence > 5.0
        
        # Calculate overall confidence (0-100 scale)
        overall_confidence = min(100, (verification_confidence * 50) + (min(avg_confidence, 50)))
        
        result = {
            'detected': watermark_detected,
            'extracted_text': extracted_text if is_valid else "",
            'bits_extracted': len(extracted_bits),
            'bit_string': bit_string[:100] + '...' if len(bit_string) > 100 else bit_string,
            'signal_confidence': avg_confidence,  # DCT signal strength
            'verification_confidence': verification_confidence,  # Magic + checksum
            'overall_confidence': overall_confidence,  # Combined score (0-100)
            'has_original': original_image is not None,
            'ecc_applied': len(extracted_bits) >= expected_bits * 3,
            'magic_verified': is_valid
        }
        
        logger.info(f"Detection result: {watermark_detected}")
        if is_valid:
            logger.info(f"Extracted text: '{extracted_text}'")
        else:
            logger.info(f"No valid watermark found (magic header not verified)")
        logger.info(f"Signal confidence: {avg_confidence:.2f}")
        logger.info(f"Verification confidence: {verification_confidence:.2f}")
        logger.info(f"Overall confidence: {overall_confidence:.1f}%")
        
        return result
    
    def detect_watermark_robust(self,
                               watermarked_image: np.ndarray,
                               original_image: np.ndarray = None,
                               expected_bits: int = 500,
                               error_correction: bool = True) -> dict:
        """
        Robust watermark detection with error correction.
        
        Uses multiple detection passes and majority voting for better accuracy.
        
        Args:
            watermarked_image: Watermarked image
            original_image: Original image (optional)
            expected_bits: Expected number of bits
            error_correction: Apply error correction
            
        Returns:
            Detection results with error correction
        """
        logger.info("Running robust watermark detection...")
        
        # First pass: standard detection
        result = self.detect_watermark(watermarked_image, original_image, expected_bits)
        
        if error_correction and len(result['extracted_text']) > 0:
            # Apply simple error correction (assuming 3x repetition)
            bit_string = result['bit_string'].replace('...', '')
            
            if len(bit_string) >= 300:  # Minimum for 3x repetition
                # Try to decode with repetition code
                chunk_size = len(bit_string) // 3
                corrected_bits = []
                
                for i in range(min(chunk_size, 500)):
                    try:
                        bits = [
                            bit_string[i] if i < len(bit_string) else '0',
                            bit_string[i + chunk_size] if i + chunk_size < len(bit_string) else '0',
                            bit_string[i + 2*chunk_size] if i + 2*chunk_size < len(bit_string) else '0'
                        ]
                        # Majority voting
                        corrected_bit = max(set(bits), key=bits.count)
                        corrected_bits.append(corrected_bit)
                    except:
                        corrected_bits.append('0')
                
                corrected_string = ''.join(corrected_bits)
                corrected_text = self._bits_to_text(corrected_string)
                
                result['corrected_text'] = corrected_text
                result['error_correction_applied'] = True
                
                logger.info(f"After error correction: '{corrected_text}'")
        
        return result
    
    def add_spatial_watermark(self, image: np.ndarray, text: str) -> np.ndarray:
        """
        Add subtle spatial watermark (alternative method).
        
        Args:
            image: Input image
            text: Watermark text
            
        Returns:
            Watermarked image
        """
        watermarked = image.copy()
        
        # Create noise pattern based on text hash
        seed = sum(ord(c) for c in text)
        np.random.seed(seed)
        
        # Generate subtle noise
        noise = np.random.randn(*image.shape) * 2
        
        # Add to image
        watermarked = np.clip(watermarked + noise, 0, 255).astype(np.uint8)
        
        return watermarked


def add_invisible_watermark(input_path: str, 
                           output_path: str,
                           watermark_text: str = "DeepSafe Protected",
                           strength: float = 15.0) -> bool:  # Increased default
    """
    Add invisible watermark to image.
    
    Args:
        input_path: Input image path
        output_path: Output image path
        watermark_text: Text to embed
        strength: Watermark strength (10-20 recommended, default 15)
        
    Returns:
        Success status
    """
    try:
        logger.info(f"Loading image: {input_path}")
        
        # Load image with OpenCV (BGR)
        img = cv2.imread(input_path)
        
        if img is None:
            logger.error(f"Failed to load image: {input_path}")
            return False
        
        logger.info(f"Embedding watermark: '{watermark_text}'")
        
        # Initialize watermarker
        watermarker = InvisibleWatermark(strength=strength)
        
        # Embed watermark
        watermarked = watermarker.embed_watermark(img, watermark_text)
        
        # Save
        logger.info(f"Saving watermarked image: {output_path}")
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        cv2.imwrite(output_path, watermarked, [cv2.IMWRITE_JPEG_QUALITY, 95])
        
        logger.info("✓ Watermark embedded successfully")
        return True
        
    except Exception as e:
        logger.error(f"Error embedding watermark: {e}")
        import traceback
        traceback.print_exc()
        return False


def detect_invisible_watermark(watermarked_path: str,
                               original_path: str = None,
                               expected_bits: int = 500,
                               strength: float = 15.0) -> dict:  # Increased default
    """
    Detect and extract watermark from image.
    
    Args:
        watermarked_path: Path to watermarked image
        original_path: Path to original image (optional, improves accuracy)
        expected_bits: Expected number of watermark bits
        strength: Watermark strength used during embedding (default 15)
        
    Returns:
        Dictionary with detection results:
        - detected: Boolean indicating if watermark found
        - extracted_text: Extracted watermark text
        - signal_confidence: DCT signal strength
        - verification_confidence: Magic header + checksum verification (0-1)
        - overall_confidence: Combined confidence score (0-100)
        - magic_verified: Whether magic header was valid
        - has_original: Whether original image was provided
    """
    try:
        logger.info(f"Loading watermarked image: {watermarked_path}")
        
        # Load watermarked image
        watermarked = cv2.imread(watermarked_path)
        
        if watermarked is None:
            logger.error(f"Failed to load watermarked image: {watermarked_path}")
            return {'detected': False, 'error': 'Failed to load image'}
        
        # Load original if provided
        original = None
        if original_path:
            logger.info(f"Loading original image: {original_path}")
            original = cv2.imread(original_path)
            if original is None:
                logger.warning(f"Failed to load original image: {original_path}")
        
        # Initialize detector
        detector = InvisibleWatermark(strength=strength)
        
        # Detect watermark
        result = detector.detect_watermark(watermarked, original, expected_bits)
        
        return result
        
    except Exception as e:
        logger.error(f"Error detecting watermark: {e}")
        import traceback
        traceback.print_exc()
        return {'detected': False, 'error': str(e)}


def main():
    """Command-line interface for invisible watermarking."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Add invisible watermark to images'
    )
    parser.add_argument('input', type=str, help='Input image path')
    parser.add_argument('output', type=str, help='Output image path')
    parser.add_argument(
        '--text',
        type=str,
        default='DeepSafe Protected',
        help='Watermark text'
    )
    parser.add_argument(
        '--strength',
        type=float,
        default=10.0,
        help='Watermark strength (5-15, default: 10)'
    )
    
    args = parser.parse_args()
    
    logger.info("=" * 60)
    logger.info("INVISIBLE WATERMARK EMBEDDING")
    logger.info("=" * 60)
    
    success = add_invisible_watermark(
        args.input,
        args.output,
        args.text,
        args.strength
    )
    
    if success:
        logger.info("=" * 60)
        logger.info("WATERMARK EMBEDDING COMPLETE")
        logger.info("=" * 60)
        return 0
    else:
        logger.error("Watermark embedding failed")
        return 1


if __name__ == "__main__":
    import sys
    sys.exit(main())
