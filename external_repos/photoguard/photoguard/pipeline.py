"""
PhotoGuard Pipeline

Main orchestrator for multi-layer image protection.
Coordinates PhotoGuard, Fawkes, Mist, and metadata layers.
"""

import os
from dataclasses import dataclass, field
from typing import Optional, List, Union
from pathlib import Path
from PIL import Image
import warnings

from photoguard.core.photoguard import PhotoGuardProtector
from photoguard.utils import validate_image_path, ensure_output_dir


@dataclass
class ProtectionConfig:
    """Configuration for image protection pipeline."""
    
    # PhotoGuard settings
    photoguard_enabled: bool = True
    epsilon: float = 8/255
    num_iterations: int = 100
    step_size: float = 2/255
    
    # Fawkes settings (coming soon)
    fawkes_enabled: bool = False
    fawkes_mode: str = "low"  # low, mid, high
    
    # Mist settings (coming soon)
    mist_enabled: bool = False
    mist_strength: float = 0.1
    
    # Metadata settings (coming soon)
    add_watermark: bool = False
    add_c2pa: bool = False
    
    # General settings
    use_gpu: bool = True
    preserve_metadata: bool = True
    output_quality: int = 95
    
    def __post_init__(self):
        """Validate configuration."""
        if not any([self.photoguard_enabled, self.fawkes_enabled, self.mist_enabled]):
            warnings.warn("No protection layers enabled! Image will be unchanged.")


class PhotoGuardPipeline:
    """
    Main pipeline for applying multi-layer protection to images.
    
    Example:
        >>> pipeline = PhotoGuardPipeline()
        >>> pipeline.protect("photo.jpg", "photo_protected.jpg")
    """
    
    def __init__(self, config: Optional[ProtectionConfig] = None):
        """
        Initialize protection pipeline.
        
        Args:
            config: Protection configuration (uses defaults if None)
        """
        self.config = config or ProtectionConfig()
        
        # Initialize enabled protectors
        self.photoguard = None
        if self.config.photoguard_enabled:
            self.photoguard = PhotoGuardProtector(
                epsilon=self.config.epsilon,
                num_iterations=self.config.num_iterations,
                step_size=self.config.step_size,
                use_gpu=self.config.use_gpu
            )
        
        # Placeholders for future layers
        self.fawkes = None
        self.mist = None
        
        print("Pipeline initialized with layers:")
        print(f"  ✓ PhotoGuard: {self.config.photoguard_enabled}")
        print(f"  ○ Fawkes: {self.config.fawkes_enabled} (coming soon)")
        print(f"  ○ Mist: {self.config.mist_enabled} (coming soon)")
    
    def protect(
        self,
        input_path: Union[str, Path],
        output_path: Optional[Union[str, Path]] = None,
        return_image: bool = False
    ) -> Union[str, Image.Image]:
        """
        Protect a single image.
        
        Args:
            input_path: Path to input image
            output_path: Path to save protected image (auto-generated if None)
            return_image: Return PIL Image instead of saving
        
        Returns:
            Path to protected image or PIL Image object
        """
        # Validate input
        input_path = validate_image_path(input_path)
        
        # Load image
        print(f"\n📸 Loading image: {input_path}")
        image = Image.open(input_path).convert("RGB")
        original_size = image.size
        print(f"   Size: {original_size[0]}x{original_size[1]}")
        
        # Apply protection layers sequentially
        protected_image = image
        
        # Layer 1: PhotoGuard
        if self.config.photoguard_enabled and self.photoguard:
            print("\n🛡️  Applying PhotoGuard protection...")
            protected_image = self.photoguard.protect_image(
                protected_image,
                return_type="pil"
            )
            
            # Calculate metrics
            metrics = self.photoguard.calculate_metrics(image, protected_image)
            print(f"   PSNR: {metrics['psnr']:.2f} dB (higher is better)")
            print(f"   Max pixel change: {metrics['l_infinity']*255:.2f}/255")
        
        # Layer 2: Fawkes (placeholder)
        if self.config.fawkes_enabled:
            print("\n👤 Applying Fawkes protection...")
            print("   ⚠️  Not yet implemented - coming soon!")
            # protected_image = self.fawkes.protect(protected_image)
        
        # Layer 3: Mist (placeholder)
        if self.config.mist_enabled:
            print("\n🌫️  Applying Mist protection...")
            print("   ⚠️  Not yet implemented - coming soon!")
            # protected_image = self.mist.protect(protected_image)
        
        # Return image directly if requested
        if return_image:
            return protected_image
        
        # Generate output path if not provided
        if output_path is None:
            input_path_obj = Path(input_path)
            output_path = input_path_obj.parent / f"{input_path_obj.stem}_protected{input_path_obj.suffix}"
        else:
            output_path = Path(output_path)
        
        # Ensure output directory exists
        ensure_output_dir(output_path)
        
        # Save protected image
        print(f"\n💾 Saving protected image: {output_path}")
        protected_image.save(
            output_path,
            quality=self.config.output_quality,
            optimize=True
        )
        
        print("✅ Protection complete!")
        return str(output_path)
    
    def protect_batch(
        self,
        input_dir: Union[str, Path],
        output_dir: Optional[Union[str, Path]] = None,
        extensions: List[str] = None
    ) -> List[str]:
        """
        Protect all images in a directory.
        
        Args:
            input_dir: Directory containing images to protect
            output_dir: Directory to save protected images (auto-generated if None)
            extensions: List of file extensions to process (default: common image formats)
        
        Returns:
            List of paths to protected images
        """
        input_dir = Path(input_dir)
        if not input_dir.is_dir():
            raise ValueError(f"Input directory does not exist: {input_dir}")
        
        # Default extensions
        if extensions is None:
            extensions = ['.jpg', '.jpeg', '.png', '.webp', '.tiff', '.bmp']
        
        # Find all images
        image_files = []
        for ext in extensions:
            image_files.extend(input_dir.glob(f"*{ext}"))
            image_files.extend(input_dir.glob(f"*{ext.upper()}"))
        
        if not image_files:
            print(f"⚠️  No images found in {input_dir}")
            return []
        
        print(f"\n📁 Found {len(image_files)} images to protect")
        
        # Setup output directory
        if output_dir is None:
            output_dir = input_dir / "protected"
        else:
            output_dir = Path(output_dir)
        
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Process each image
        protected_paths = []
        for i, image_path in enumerate(image_files, 1):
            print(f"\n{'='*60}")
            print(f"Processing {i}/{len(image_files)}: {image_path.name}")
            print('='*60)
            
            try:
                output_path = output_dir / image_path.name
                result = self.protect(image_path, output_path)
                protected_paths.append(result)
            except Exception as e:
                print(f"❌ Error processing {image_path.name}: {e}")
                continue
        
        print(f"\n{'='*60}")
        print(f"✅ Batch processing complete!")
        print(f"   Protected: {len(protected_paths)}/{len(image_files)} images")
        print(f"   Output directory: {output_dir}")
        print('='*60)
        
        return protected_paths
    
    def get_protection_info(self, image_path: Union[str, Path]) -> dict:
        """
        Get information about an image's protection status.
        
        Args:
            image_path: Path to image
        
        Returns:
            Dictionary with protection metadata
        """
        # This will be expanded when we add C2PA metadata
        image = Image.open(image_path)
        
        return {
            "path": str(image_path),
            "size": image.size,
            "format": image.format,
            "mode": image.mode,
            "has_c2pa": False,  # TODO: Check for C2PA metadata
            "has_watermark": False,  # TODO: Check for watermark
        }
