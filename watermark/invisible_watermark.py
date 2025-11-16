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

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[WATERMARK] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)


class InvisibleWatermark:
    """DCT-based invisible watermark embedder."""
    
    def __init__(self, strength: float = 10.0):
        """
        Initialize watermark embedder.
        
        Args:
            strength: Watermark strength (5-15 recommended)
        """
        self.strength = strength
        logger.info(f"Watermark strength: {strength}")
    
    def embed_watermark(self, 
                       image: np.ndarray, 
                       watermark_text: str) -> np.ndarray:
        """
        Embed invisible watermark using DCT.
        
        Args:
            image: Input image as numpy array (BGR)
            watermark_text: Text to embed
            
        Returns:
            Watermarked image
        """
        # Convert text to binary
        watermark_bits = self._text_to_bits(watermark_text)
        
        # Work on blue channel (least perceptible)
        blue_channel = image[:, :, 0].astype(np.float32)
        
        # Apply DCT
        dct = cv2.dct(blue_channel)
        
        # Embed watermark in mid-frequency coefficients
        h, w = dct.shape
        bit_index = 0
        
        # Embed in 8x8 blocks
        for i in range(8, min(h-8, 100), 8):
            for j in range(8, min(w-8, 100), 8):
                if bit_index >= len(watermark_bits):
                    break
                
                # Embed bit in DCT coefficient
                if watermark_bits[bit_index] == '1':
                    dct[i, j] += self.strength
                else:
                    dct[i, j] -= self.strength
                
                bit_index += 1
            
            if bit_index >= len(watermark_bits):
                break
        
        # Inverse DCT
        blue_watermarked = cv2.idct(dct)
        
        # Replace blue channel
        watermarked = image.copy()
        watermarked[:, :, 0] = np.clip(blue_watermarked, 0, 255).astype(np.uint8)
        
        logger.info(f"Embedded {bit_index} bits")
        return watermarked
    
    def _text_to_bits(self, text: str) -> str:
        """Convert text to binary string."""
        bits = ''.join(format(ord(c), '08b') for c in text)
        return bits[:500]  # Limit to 500 bits
    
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
                           strength: float = 10.0) -> bool:
    """
    Add invisible watermark to image.
    
    Args:
        input_path: Input image path
        output_path: Output image path
        watermark_text: Text to embed
        strength: Watermark strength
        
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
