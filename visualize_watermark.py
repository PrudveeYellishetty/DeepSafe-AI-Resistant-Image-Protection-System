"""
Visual Watermark Comparison Tool
Creates side-by-side visualizations to show watermark effects.
"""

import os
import sys
import numpy as np
import cv2
import matplotlib.pyplot as plt
from pathlib import Path

def visualize_watermark_comparison():
    """Create visual comparison of original vs watermarked image."""
    
    original_path = "photo1_resized.jpg"
    watermarked_path = "output/watermark/test_invisible_watermark.jpg"
    
    if not os.path.exists(original_path) or not os.path.exists(watermarked_path):
        print("❌ Required images not found")
        return
    
    # Load images
    original = cv2.imread(original_path)
    watermarked = cv2.imread(watermarked_path)
    
    # Convert BGR to RGB for matplotlib
    original_rgb = cv2.cvtColor(original, cv2.COLOR_BGR2RGB)
    watermarked_rgb = cv2.cvtColor(watermarked, cv2.COLOR_BGR2RGB)
    
    # Calculate difference (amplified for visibility)
    diff = np.abs(original.astype(float) - watermarked.astype(float))
    diff_amplified = np.clip(diff * 50, 0, 255).astype(np.uint8)
    diff_amplified_rgb = cv2.cvtColor(diff_amplified, cv2.COLOR_BGR2RGB)
    
    # Create figure
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    fig.suptitle('Watermark Analysis: Original vs Watermarked', fontsize=16, fontweight='bold')
    
    # Row 1: Spatial domain
    axes[0, 0].imshow(original_rgb)
    axes[0, 0].set_title('Original Image')
    axes[0, 0].axis('off')
    
    axes[0, 1].imshow(watermarked_rgb)
    axes[0, 1].set_title('Watermarked Image\n(Visually Identical)')
    axes[0, 1].axis('off')
    
    axes[0, 2].imshow(diff_amplified_rgb)
    axes[0, 2].set_title('Difference (50x Amplified)\nBlue Channel Changes Visible')
    axes[0, 2].axis('off')
    
    # Row 2: Frequency domain (DCT)
    original_blue = original[:, :, 0].astype(np.float32)
    watermarked_blue = watermarked[:, :, 0].astype(np.float32)
    
    original_dct = cv2.dct(original_blue)
    watermarked_dct = cv2.dct(watermarked_blue)
    dct_diff = watermarked_dct - original_dct
    
    # Visualize DCT coefficients (log scale for visibility)
    dct_vis_original = np.log(np.abs(original_dct) + 1)
    dct_vis_watermarked = np.log(np.abs(watermarked_dct) + 1)
    dct_vis_diff = np.abs(dct_diff)
    
    axes[1, 0].imshow(dct_vis_original, cmap='hot')
    axes[1, 0].set_title('Original DCT Coefficients\n(Blue Channel)')
    axes[1, 0].axis('off')
    
    axes[1, 1].imshow(dct_vis_watermarked, cmap='hot')
    axes[1, 1].set_title('Watermarked DCT Coefficients\n(Blue Channel)')
    axes[1, 1].axis('off')
    
    axes[1, 2].imshow(dct_vis_diff, cmap='hot')
    axes[1, 2].set_title('DCT Difference\n(Watermark in Frequency Domain)')
    axes[1, 2].axis('off')
    
    plt.tight_layout()
    
    # Save figure
    output_path = "output/watermark/watermark_analysis.png"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"✓ Visualization saved: {output_path}")
    
    plt.close()
    
    # Create histograms
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    fig.suptitle('Pixel Value Distribution Comparison', fontsize=14, fontweight='bold')
    
    for i, (channel, color) in enumerate([(0, 'blue'), (1, 'green'), (2, 'red')]):
        axes[i].hist(original[:,:,i].flatten(), bins=50, alpha=0.5, label='Original', color=color)
        axes[i].hist(watermarked[:,:,i].flatten(), bins=50, alpha=0.5, label='Watermarked', color=color, linestyle='--')
        axes[i].set_title(f'{color.capitalize()} Channel')
        axes[i].set_xlabel('Pixel Value')
        axes[i].set_ylabel('Frequency')
        axes[i].legend()
        axes[i].grid(alpha=0.3)
    
    plt.tight_layout()
    
    histogram_path = "output/watermark/pixel_distribution.png"
    plt.savefig(histogram_path, dpi=150, bbox_inches='tight')
    print(f"✓ Histogram saved: {histogram_path}")
    
    plt.close()


def visualize_dct_watermark_region():
    """Zoom into the watermark region in DCT domain."""
    
    original_path = "photo1_resized.jpg"
    watermarked_path = "output/watermark/test_invisible_watermark.jpg"
    
    if not os.path.exists(original_path) or not os.path.exists(watermarked_path):
        print("❌ Required images not found")
        return
    
    # Load images
    original = cv2.imread(original_path)
    watermarked = cv2.imread(watermarked_path)
    
    # Extract blue channel and apply DCT
    original_blue = original[:, :, 0].astype(np.float32)
    watermarked_blue = watermarked[:, :, 0].astype(np.float32)
    
    original_dct = cv2.dct(original_blue)
    watermarked_dct = cv2.dct(watermarked_blue)
    dct_diff = watermarked_dct - original_dct
    
    # Focus on watermark region (8:100, 8:100)
    region = dct_diff[8:100, 8:100]
    
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('DCT Watermark Region Analysis (8:100, 8:100)', fontsize=14, fontweight='bold')
    
    # Heatmap of differences
    im1 = axes[0].imshow(region, cmap='RdBu', vmin=-15, vmax=15)
    axes[0].set_title('DCT Coefficient Modifications\n(Red = +10, Blue = -10)')
    axes[0].set_xlabel('X Coefficient')
    axes[0].set_ylabel('Y Coefficient')
    plt.colorbar(im1, ax=axes[0])
    
    # Histogram of modifications
    axes[1].hist(region.flatten(), bins=50, edgecolor='black')
    axes[1].set_title('Distribution of DCT Changes')
    axes[1].set_xlabel('DCT Coefficient Change')
    axes[1].set_ylabel('Frequency')
    axes[1].axvline(10, color='red', linestyle='--', label='+10 (strength)')
    axes[1].axvline(-10, color='blue', linestyle='--', label='-10 (strength)')
    axes[1].legend()
    axes[1].grid(alpha=0.3)
    
    plt.tight_layout()
    
    dct_region_path = "output/watermark/dct_watermark_region.png"
    plt.savefig(dct_region_path, dpi=150, bbox_inches='tight')
    print(f"✓ DCT region analysis saved: {dct_region_path}")
    
    plt.close()


def print_statistics():
    """Print detailed statistics about the watermarking."""
    
    original_path = "photo1_resized.jpg"
    watermarked_path = "output/watermark/test_invisible_watermark.jpg"
    
    if not os.path.exists(original_path) or not os.path.exists(watermarked_path):
        print("❌ Required images not found")
        return
    
    original = cv2.imread(original_path)
    watermarked = cv2.imread(watermarked_path)
    
    print("\n" + "="*80)
    print("DETAILED WATERMARK STATISTICS")
    print("="*80)
    
    # Spatial domain
    pixel_diff = np.abs(original.astype(float) - watermarked.astype(float))
    
    print("\n📊 SPATIAL DOMAIN (Pixel Changes):")
    print(f"  Total pixels: {original.size:,}")
    print(f"  Pixels modified: {np.sum(pixel_diff > 0):,} ({100*np.sum(pixel_diff > 0)/original.size:.2f}%)")
    print(f"  Average change: {np.mean(pixel_diff):.4f} (out of 255)")
    print(f"  Max change: {np.max(pixel_diff):.4f}")
    print(f"  Standard deviation: {np.std(pixel_diff):.4f}")
    
    # Channel-specific
    print("\n📺 CHANNEL-SPECIFIC CHANGES:")
    for i, channel in enumerate(['Blue', 'Green', 'Red']):
        ch_diff = np.abs(original[:,:,i].astype(float) - watermarked[:,:,i].astype(float))
        pixels_changed = np.sum(ch_diff > 0)
        print(f"  {channel:5s}: {pixels_changed:,} pixels modified ({100*pixels_changed/ch_diff.size:.2f}%)")
    
    # Frequency domain
    original_blue = original[:, :, 0].astype(np.float32)
    watermarked_blue = watermarked[:, :, 0].astype(np.float32)
    
    original_dct = cv2.dct(original_blue)
    watermarked_dct = cv2.dct(watermarked_blue)
    dct_diff = watermarked_dct - original_dct
    
    print("\n🌊 FREQUENCY DOMAIN (DCT Coefficients):")
    print(f"  Total DCT coefficients: {original_dct.size:,}")
    print(f"  Coefficients modified: {np.sum(np.abs(dct_diff) > 1):,}")
    print(f"  Average change: {np.mean(np.abs(dct_diff)):.4f}")
    print(f"  Max change: {np.max(np.abs(dct_diff)):.4f}")
    
    # Watermark region
    watermark_region = dct_diff[8:100, 8:100]
    print(f"\n🎯 WATERMARK REGION (8:100, 8:100):")
    print(f"  Region size: {watermark_region.size:,} coefficients")
    print(f"  Coefficients with |change| > 5: {np.sum(np.abs(watermark_region) > 5):,}")
    print(f"  Average |change|: {np.mean(np.abs(watermark_region)):.4f}")
    print(f"  Max change: {np.max(np.abs(watermark_region)):.4f}")
    
    # Image quality
    mse = np.mean((original.astype(float) - watermarked.astype(float)) ** 2)
    psnr = 10 * np.log10(255**2 / mse) if mse > 0 else float('inf')
    
    print(f"\n📈 IMAGE QUALITY METRICS:")
    print(f"  PSNR: {psnr:.2f} dB")
    print(f"  MSE: {mse:.6f}")
    
    if psnr > 50:
        print(f"  Quality: ⭐⭐⭐⭐⭐ Excellent (Watermark is truly invisible)")
    elif psnr > 40:
        print(f"  Quality: ⭐⭐⭐⭐ Very Good")
    elif psnr > 30:
        print(f"  Quality: ⭐⭐⭐ Good")
    else:
        print(f"  Quality: ⭐⭐ Fair")
    
    print("\n" + "="*80)


def main():
    """Run all visualizations."""
    print("=" * 80)
    print("  WATERMARK VISUALIZATION TOOL")
    print("=" * 80)
    
    print("\n📊 Generating visualizations...")
    
    try:
        print("\n1. Creating comparison visualizations...")
        visualize_watermark_comparison()
        
        print("\n2. Analyzing DCT watermark region...")
        visualize_dct_watermark_region()
        
        print("\n3. Computing statistics...")
        print_statistics()
        
        print("\n" + "="*80)
        print("✓ ALL VISUALIZATIONS COMPLETE!")
        print("="*80)
        print("\nGenerated files:")
        print("  - output/watermark/watermark_analysis.png")
        print("  - output/watermark/pixel_distribution.png")
        print("  - output/watermark/dct_watermark_region.png")
        print("\nOpen these images to see the watermark analysis!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
