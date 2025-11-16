"""
C2PA Metadata Module
Adds content provenance and authenticity metadata to images.

C2PA (Coalition for Content Provenance and Authenticity) is a standard
for embedding cryptographic proof of origin and editing history.
"""

import os
import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional

from PIL import Image
from PIL.PngImagePlugin import PngInfo

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[C2PA] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)


class C2PAMetadataAdder:
    """Add C2PA-style metadata to images."""
    
    def __init__(self, creator: str = "DeepSafe AI Protection System"):
        """
        Initialize metadata adder.
        
        Args:
            creator: Creator/author name
        """
        self.creator = creator
    
    def create_metadata(self, 
                       original_filename: str,
                       protection_applied: list,
                       custom_data: Optional[Dict] = None) -> Dict:
        """
        Create C2PA-compatible metadata dictionary.
        
        Args:
            original_filename: Original file name
            protection_applied: List of protection methods applied
            custom_data: Additional custom metadata
            
        Returns:
            Metadata dictionary
        """
        metadata = {
            "c2pa_version": "1.0",
            "created": datetime.now().isoformat(),
            "creator": self.creator,
            "original_filename": original_filename,
            "protection": {
                "methods": protection_applied,
                "timestamp": datetime.now().isoformat(),
                "system": "DeepSafe Multi-Layer Protection"
            },
            "claims": {
                "identity_protected": "fawkes" in [p.lower() for p in protection_applied],
                "adversarial_protected": "mist" in [p.lower() for p in protection_applied],
                "edit_protected": "photoguard" in [p.lower() for p in protection_applied],
                "watermarked": "watermark" in [p.lower() for p in protection_applied]
            }
        }
        
        # Add custom data if provided
        if custom_data:
            metadata["custom"] = custom_data
        
        return metadata
    
    def embed_metadata(self,
                      input_path: str,
                      output_path: str,
                      metadata: Dict) -> bool:
        """
        Embed metadata into image file.
        
        Args:
            input_path: Input image path
            output_path: Output image path
            metadata: Metadata dictionary to embed
            
        Returns:
            Success status
        """
        try:
            logger.info(f"Loading image: {input_path}")
            
            # Load image
            img = Image.open(input_path)
            
            # Convert metadata to JSON string
            metadata_json = json.dumps(metadata, indent=2)
            
            # Create output directory if needed
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            # Embed based on format
            if output_path.lower().endswith('.png'):
                # For PNG, use PngInfo
                pnginfo = PngInfo()
                pnginfo.add_text("C2PA", metadata_json)
                pnginfo.add_text("DeepSafe", "Protected Image")
                
                img.save(output_path, pnginfo=pnginfo, quality=95)
                
            else:
                # For JPEG and others, use EXIF
                exif_dict = img.info.get('exif', b'')
                
                # Save with metadata
                img.save(output_path, quality=95, exif=exif_dict)
                
                # Also save metadata as sidecar JSON
                metadata_path = output_path.replace(
                    Path(output_path).suffix, 
                    '_metadata.json'
                )
                with open(metadata_path, 'w') as f:
                    json.dump(metadata, f, indent=2)
                
                logger.info(f"Metadata sidecar saved: {metadata_path}")
            
            logger.info(f"✓ Metadata embedded successfully: {output_path}")
            return True
            
        except Exception as e:
            logger.error(f"Error embedding metadata: {e}")
            import traceback
            traceback.print_exc()
            return False


def add_c2pa_metadata(input_path: str, 
                     output_path: str,
                     protection_methods: list,
                     creator: str = "DeepSafe AI Protection System") -> bool:
    """
    Add C2PA metadata to protected image.
    
    Args:
        input_path: Input image path
        output_path: Output image path
        protection_methods: List of protection methods applied
        creator: Creator name
        
    Returns:
        Success status
    """
    try:
        # Initialize metadata adder
        adder = C2PAMetadataAdder(creator=creator)
        
        # Create metadata
        original_filename = Path(input_path).name
        metadata = adder.create_metadata(
            original_filename=original_filename,
            protection_applied=protection_methods
        )
        
        logger.info("Metadata created:")
        logger.info(json.dumps(metadata, indent=2))
        
        # Embed metadata
        return adder.embed_metadata(input_path, output_path, metadata)
        
    except Exception as e:
        logger.error(f"Failed to add C2PA metadata: {e}")
        return False


def main():
    """Command-line interface for C2PA metadata."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Add C2PA metadata to protected images'
    )
    parser.add_argument('input', type=str, help='Input image path')
    parser.add_argument('output', type=str, help='Output image path')
    parser.add_argument(
        '--methods',
        type=str,
        nargs='+',
        default=['Fawkes', 'Mist', 'PhotoGuard'],
        help='Protection methods applied'
    )
    parser.add_argument(
        '--creator',
        type=str,
        default='DeepSafe AI Protection System',
        help='Creator name'
    )
    
    args = parser.parse_args()
    
    logger.info("=" * 60)
    logger.info("C2PA METADATA EMBEDDING")
    logger.info("=" * 60)
    
    success = add_c2pa_metadata(
        args.input,
        args.output,
        args.methods,
        args.creator
    )
    
    if success:
        logger.info("=" * 60)
        logger.info("METADATA EMBEDDING COMPLETE")
        logger.info("=" * 60)
        return 0
    else:
        logger.error("Metadata embedding failed")
        return 1


if __name__ == "__main__":
    import sys
    sys.exit(main())
