"""
Command-line interface for PhotoGuard
"""

import click
from pathlib import Path
from typing import Optional

from photoguard.pipeline import PhotoGuardPipeline, ProtectionConfig
from photoguard.utils import get_image_info, compare_images, create_comparison_grid


@click.group()
@click.version_option(version="0.1.0")
def cli():
    """
    PhotoGuard - AI-Resistant Image Protection System
    
    Protect your personal photos from AI manipulation, deepfakes,
    and unauthorized training.
    """
    pass


@cli.command()
@click.argument('input_path', type=click.Path(exists=True))
@click.option('-o', '--output', 'output_path', type=click.Path(), help='Output path for protected image')
@click.option('--epsilon', type=float, default=8/255, help='Protection strength (default: 8/255)')
@click.option('--iterations', type=int, default=100, help='Number of optimization iterations')
@click.option('--no-gpu', is_flag=True, help='Disable GPU acceleration')
@click.option('--batch', is_flag=True, help='Process all images in directory')
@click.option('--quality', type=int, default=95, help='Output JPEG quality (1-100)')
@click.option('--compare', is_flag=True, help='Create before/after comparison image')
def protect(
    input_path: str,
    output_path: Optional[str],
    epsilon: float,
    iterations: int,
    no_gpu: bool,
    batch: bool,
    quality: int,
    compare: bool
):
    """
    Protect image(s) from AI manipulation.
    
    Examples:
    
        # Protect a single image
        photoguard protect photo.jpg -o photo_protected.jpg
        
        # Protect all images in a directory
        photoguard protect ./photos -o ./protected --batch
        
        # Custom protection strength
        photoguard protect photo.jpg --epsilon 0.05 --iterations 200
        
        # Create comparison image
        photoguard protect photo.jpg --compare
    """
    click.echo("🛡️  PhotoGuard - AI-Resistant Image Protection")
    click.echo("=" * 60)
    
    # Create configuration
    config = ProtectionConfig(
        photoguard_enabled=True,
        epsilon=epsilon,
        num_iterations=iterations,
        use_gpu=not no_gpu,
        output_quality=quality
    )
    
    # Initialize pipeline
    pipeline = PhotoGuardPipeline(config=config)
    
    # Process
    try:
        if batch:
            # Batch processing
            protected_paths = pipeline.protect_batch(input_path, output_path)
            click.echo(f"\n✅ Protected {len(protected_paths)} images")
        else:
            # Single image
            protected_path = pipeline.protect(input_path, output_path)
            click.echo(f"\n✅ Protected image saved to: {protected_path}")
            
            # Create comparison if requested
            if compare:
                comparison_path = Path(protected_path).parent / f"{Path(protected_path).stem}_comparison.jpg"
                create_comparison_grid(input_path, protected_path, comparison_path)
                click.echo(f"📊 Comparison saved to: {comparison_path}")
    
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        raise click.Abort()


@cli.command()
@click.argument('image_path', type=click.Path(exists=True))
def info(image_path: str):
    """
    Display information about an image.
    
    Example:
        photoguard info photo.jpg
    """
    try:
        info_dict = get_image_info(image_path)
        
        click.echo("📸 Image Information")
        click.echo("=" * 60)
        click.echo(f"Path:     {info_dict['path']}")
        click.echo(f"Size:     {info_dict['width']}x{info_dict['height']}")
        click.echo(f"Format:   {info_dict['format']}")
        click.echo(f"Mode:     {info_dict['mode']}")
        click.echo(f"File Size: {info_dict['file_size_formatted']}")
        click.echo("=" * 60)
        
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        raise click.Abort()


@cli.command()
@click.argument('image1', type=click.Path(exists=True))
@click.argument('image2', type=click.Path(exists=True))
def compare(image1: str, image2: str):
    """
    Compare two images and show differences.
    
    Useful for verifying protection quality.
    
    Example:
        photoguard compare original.jpg protected.jpg
    """
    try:
        metrics = compare_images(image1, image2)
        
        click.echo("📊 Image Comparison")
        click.echo("=" * 60)
        click.echo(f"Image 1: {image1}")
        click.echo(f"Image 2: {image2}")
        click.echo("-" * 60)
        click.echo(f"PSNR:              {metrics['psnr']:.2f} dB")
        click.echo(f"MSE:               {metrics['mse']:.4f}")
        click.echo(f"Max Difference:    {metrics['max_pixel_difference']:.2f}/255")
        click.echo(f"Mean Difference:   {metrics['mean_pixel_difference']:.2f}/255")
        click.echo(f"Identical:         {metrics['identical']}")
        click.echo("=" * 60)
        
        # Interpretation
        if metrics['psnr'] > 40:
            quality = "Excellent (visually lossless)"
        elif metrics['psnr'] > 35:
            quality = "Very Good (imperceptible differences)"
        elif metrics['psnr'] > 30:
            quality = "Good (minor visible differences)"
        else:
            quality = "Fair (visible differences)"
        
        click.echo(f"Quality: {quality}")
        
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        raise click.Abort()


@cli.command()
def config():
    """
    Show current configuration and system info.
    """
    import torch
    
    click.echo("⚙️  PhotoGuard Configuration")
    click.echo("=" * 60)
    click.echo(f"Version:       0.1.0")
    click.echo(f"PyTorch:       {torch.__version__}")
    click.echo(f"CUDA Available: {torch.cuda.is_available()}")
    
    if torch.cuda.is_available():
        click.echo(f"CUDA Version:  {torch.version.cuda}")
        click.echo(f"GPU Device:    {torch.cuda.get_device_name(0)}")
    
    click.echo("\nProtection Layers:")
    click.echo("  ✓ PhotoGuard  (Active)")
    click.echo("  ○ Fawkes      (Coming Soon)")
    click.echo("  ○ Mist        (Coming Soon)")
    click.echo("  ○ Watermark   (Coming Soon)")
    click.echo("  ○ C2PA        (Coming Soon)")
    click.echo("=" * 60)


if __name__ == '__main__':
    cli()
