"""
Utility functions for PhotoGuard
"""

import os
from pathlib import Path
from typing import Union
from PIL import Image


def validate_image_path(path: Union[str, Path]) -> Path:
    """
    Validate that an image path exists and is readable.
    
    Args:
        path: Path to image file
    
    Returns:
        Validated Path object
    
    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If file is not a valid image
    """
    path = Path(path)
    
    if not path.exists():
        raise FileNotFoundError(f"Image not found: {path}")
    
    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")
    
    # Check if it's a valid image extension
    valid_extensions = {'.jpg', '.jpeg', '.png', '.webp', '.tiff', '.bmp', '.gif'}
    if path.suffix.lower() not in valid_extensions:
        raise ValueError(f"Unsupported image format: {path.suffix}")
    
    # Try to open it to verify it's a valid image
    try:
        with Image.open(path) as img:
            img.verify()
    except Exception as e:
        raise ValueError(f"Invalid or corrupted image file: {e}")
    
    return path


def ensure_output_dir(output_path: Union[str, Path]) -> Path:
    """
    Ensure output directory exists.
    
    Args:
        output_path: Path to output file
    
    Returns:
        Path object
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    return output_path


def format_file_size(size_bytes: int) -> str:
    """
    Format file size in human-readable format.
    
    Args:
        size_bytes: Size in bytes
    
    Returns:
        Formatted string (e.g., "1.5 MB")
    """
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"


def get_image_info(image_path: Union[str, Path]) -> dict:
    """
    Get detailed information about an image.
    
    Args:
        image_path: Path to image
    
    Returns:
        Dictionary with image metadata
    """
    path = Path(image_path)
    image = Image.open(path)
    
    file_size = path.stat().st_size
    
    return {
        'path': str(path),
        'filename': path.name,
        'size': image.size,
        'width': image.width,
        'height': image.height,
        'format': image.format,
        'mode': image.mode,
        'file_size': file_size,
        'file_size_formatted': format_file_size(file_size),
    }


def compare_images(img1_path: Union[str, Path], img2_path: Union[str, Path]) -> dict:
    """
    Compare two images and calculate difference metrics.
    
    Args:
        img1_path: Path to first image
        img2_path: Path to second image
    
    Returns:
        Dictionary with comparison metrics
    """
    import numpy as np
    
    img1 = Image.open(img1_path).convert('RGB')
    img2 = Image.open(img2_path).convert('RGB')
    
    # Ensure same size
    if img1.size != img2.size:
        img2 = img2.resize(img1.size, Image.LANCZOS)
    
    # Convert to arrays
    arr1 = np.array(img1).astype(np.float32)
    arr2 = np.array(img2).astype(np.float32)
    
    # Calculate metrics
    diff = np.abs(arr1 - arr2)
    max_diff = np.max(diff)
    mean_diff = np.mean(diff)
    
    # MSE and PSNR
    mse = np.mean((arr1 - arr2) ** 2)
    if mse > 0:
        psnr = 10 * np.log10(255.0 ** 2 / mse)
    else:
        psnr = float('inf')
    
    return {
        'max_pixel_difference': max_diff,
        'mean_pixel_difference': mean_diff,
        'mse': mse,
        'psnr': psnr,
        'identical': max_diff == 0
    }


def create_comparison_grid(
    original_path: Union[str, Path],
    protected_path: Union[str, Path],
    output_path: Union[str, Path]
) -> str:
    """
    Create a side-by-side comparison image.
    
    Args:
        original_path: Path to original image
        protected_path: Path to protected image
        output_path: Path to save comparison
    
    Returns:
        Path to comparison image
    """
    from PIL import ImageDraw, ImageFont
    
    original = Image.open(original_path).convert('RGB')
    protected = Image.open(protected_path).convert('RGB')
    
    # Ensure same size
    if original.size != protected.size:
        protected = protected.resize(original.size, Image.LANCZOS)
    
    # Create side-by-side canvas
    width, height = original.size
    canvas = Image.new('RGB', (width * 2 + 20, height + 60), 'white')
    
    # Paste images
    canvas.paste(original, (0, 40))
    canvas.paste(protected, (width + 20, 40))
    
    # Add labels
    draw = ImageDraw.Draw(canvas)
    try:
        # Try to use a nice font
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
    except:
        # Fallback to default font
        font = ImageFont.load_default()
    
    draw.text((width // 2 - 50, 10), "Original", fill='black', font=font)
    draw.text((width + width // 2 - 30, 10), "Protected", fill='black', font=font)
    
    # Save
    canvas.save(output_path, quality=95)
    return str(output_path)
