#!/usr/bin/env python3
"""
DeepSafe Protection Analysis CLI
Generates heatmaps, difference maps, and comprehensive analysis
comparing original and protected images.

Usage:
    python analyze_protection.py original.jpg protected.jpg
    python analyze_protection.py original.jpg protected.jpg --output-dir analysis_results
"""

import cv2
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
from pathlib import Path
import argparse
import json
from datetime import datetime
import sys


def compute_psnr(img1, img2):
    """Compute Peak Signal-to-Noise Ratio"""
    mse = np.mean((img1.astype(float) - img2.astype(float)) ** 2)
    if mse == 0:
        return float('inf')
    max_pixel = 255.0
    psnr = 20 * np.log10(max_pixel / np.sqrt(mse))
    return psnr


def compute_ssim_manual(img1, img2):
    """Simple SSIM approximation"""
    C1 = (0.01 * 255) ** 2
    C2 = (0.03 * 255) ** 2
    
    img1 = img1.astype(np.float64)
    img2 = img2.astype(np.float64)
    
    mu1 = cv2.GaussianBlur(img1, (11, 11), 1.5)
    mu2 = cv2.GaussianBlur(img2, (11, 11), 1.5)
    
    mu1_sq = mu1 ** 2
    mu2_sq = mu2 ** 2
    mu1_mu2 = mu1 * mu2
    
    sigma1_sq = cv2.GaussianBlur(img1 ** 2, (11, 11), 1.5) - mu1_sq
    sigma2_sq = cv2.GaussianBlur(img2 ** 2, (11, 11), 1.5) - mu2_sq
    sigma12 = cv2.GaussianBlur(img1 * img2, (11, 11), 1.5) - mu1_mu2
    
    ssim_map = ((2 * mu1_mu2 + C1) * (2 * sigma12 + C2)) / \
               ((mu1_sq + mu2_sq + C1) * (sigma1_sq + sigma2_sq + C2))
    
    return ssim_map.mean()


def generate_heatmap(original_path, protected_path, output_path):
    """Generate 3-panel heatmap: Original | Protected | Perturbation Heatmap"""
    print("📊 Generating perturbation heatmap...")
    
    # Load images
    img1_bgr = cv2.imread(str(original_path))
    img2_bgr = cv2.imread(str(protected_path))
    
    if img1_bgr is None or img2_bgr is None:
        raise ValueError("Failed to load images")
    
    # Resize to match if needed
    if img1_bgr.shape != img2_bgr.shape:
        img2_bgr = cv2.resize(img2_bgr, (img1_bgr.shape[1], img1_bgr.shape[0]))
    
    # Convert BGR to RGB for matplotlib
    img1_rgb = cv2.cvtColor(img1_bgr, cv2.COLOR_BGR2RGB)
    img2_rgb = cv2.cvtColor(img2_bgr, cv2.COLOR_BGR2RGB)
    
    # Compute absolute difference
    diff = np.abs(img1_bgr.astype(float) - img2_bgr.astype(float))
    
    # Aggregate across color channels (L2 norm)
    diff_magnitude = np.sqrt(np.sum(diff ** 2, axis=2))
    
    # Normalize to 0-1 range with percentile-based scaling
    if diff_magnitude.max() > 0:
        p95 = np.percentile(diff_magnitude, 95)
        diff_normalized = np.clip(diff_magnitude / p95, 0, 1)
    else:
        diff_normalized = diff_magnitude
    
    # Create 3-panel comparison
    fig, axes = plt.subplots(1, 3, figsize=(20, 7))
    
    # Original image
    axes[0].imshow(img1_rgb)
    axes[0].set_title('Original Image', fontsize=16, fontweight='bold', pad=15)
    axes[0].axis('off')
    
    # Protected image
    axes[1].imshow(img2_rgb)
    axes[1].set_title('Protected Image', fontsize=16, fontweight='bold', pad=15)
    axes[1].axis('off')
    
    # Heatmap
    im = axes[2].imshow(diff_normalized, cmap='jet', interpolation='bilinear')
    axes[2].set_title('Perturbation Heatmap', fontsize=16, fontweight='bold', pad=15)
    axes[2].axis('off')
    
    # Add colorbar
    cbar = plt.colorbar(im, ax=axes[2], fraction=0.046, pad=0.04)
    cbar.set_label('Perturbation Intensity', rotation=270, labelpad=25, fontsize=12)
    
    # Add statistics
    max_diff = diff_magnitude.max()
    mean_diff = diff_magnitude.mean()
    fig.text(0.5, 0.02, 
             f'Max Perturbation: {max_diff:.2f} | Mean Perturbation: {mean_diff:.2f} | '
             f'Red=High Change, Blue=Low Change',
             ha='center', fontsize=11, style='italic')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close(fig)
    
    print(f"✅ Heatmap saved: {output_path}")
    return {
        'max_perturbation': float(max_diff),
        'mean_perturbation': float(mean_diff),
        'median_perturbation': float(np.median(diff_magnitude))
    }


def generate_difference_map(original_path, protected_path, output_path):
    """Generate amplified difference map"""
    print("🔍 Generating difference map (5× amplified)...")
    
    # Load images
    img1_bgr = cv2.imread(str(original_path))
    img2_bgr = cv2.imread(str(protected_path))
    
    # Resize to match
    if img1_bgr.shape != img2_bgr.shape:
        img2_bgr = cv2.resize(img2_bgr, (img1_bgr.shape[1], img1_bgr.shape[0]))
    
    # Convert to RGB
    img1_rgb = cv2.cvtColor(img1_bgr, cv2.COLOR_BGR2RGB)
    img2_rgb = cv2.cvtColor(img2_bgr, cv2.COLOR_BGR2RGB)
    
    # Compute absolute difference
    diff = cv2.absdiff(img1_bgr, img2_bgr)
    diff_rgb = cv2.cvtColor(diff, cv2.COLOR_BGR2RGB)
    
    # Amplify differences (5x)
    diff_amplified = np.clip(diff_rgb.astype(float) * 5, 0, 255).astype(np.uint8)
    
    # Create 3-panel comparison
    fig, axes = plt.subplots(1, 3, figsize=(20, 7))
    
    axes[0].imshow(img1_rgb)
    axes[0].set_title('Original Image', fontsize=16, fontweight='bold', pad=15)
    axes[0].axis('off')
    
    axes[1].imshow(img2_rgb)
    axes[1].set_title('Protected Image', fontsize=16, fontweight='bold', pad=15)
    axes[1].axis('off')
    
    axes[2].imshow(diff_amplified)
    axes[2].set_title('Difference Map (5× Amplified)', fontsize=16, fontweight='bold', pad=15)
    axes[2].axis('off')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close(fig)
    
    print(f"✅ Difference map saved: {output_path}")


def generate_channel_analysis(original_path, protected_path, output_path):
    """Analyze differences per color channel"""
    print("🎨 Generating per-channel analysis...")
    
    # Load images
    img1 = cv2.imread(str(original_path))
    img2 = cv2.imread(str(protected_path))
    
    if img1.shape != img2.shape:
        img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))
    
    # Split channels (BGR)
    channels = ['Blue', 'Green', 'Red']
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    
    for i, channel_name in enumerate(channels):
        # Original channel
        axes[0, i].imshow(img1[:, :, i], cmap='gray')
        axes[0, i].set_title(f'Original - {channel_name}', fontweight='bold')
        axes[0, i].axis('off')
        
        # Difference in this channel
        diff = np.abs(img1[:, :, i].astype(float) - img2[:, :, i].astype(float))
        im = axes[1, i].imshow(diff, cmap='hot')
        axes[1, i].set_title(f'{channel_name} Channel Perturbation', fontweight='bold')
        axes[1, i].axis('off')
        plt.colorbar(im, ax=axes[1, i], fraction=0.046)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close(fig)
    
    print(f"✅ Channel analysis saved: {output_path}")


def generate_histogram_comparison(original_path, protected_path, output_path):
    """Compare color histograms"""
    print("📈 Generating histogram comparison...")
    
    # Load images
    img1 = cv2.imread(str(original_path))
    img2 = cv2.imread(str(protected_path))
    
    if img1.shape != img2.shape:
        img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))
    
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    colors = ['blue', 'green', 'red']
    channel_names = ['Blue', 'Green', 'Red']
    
    for i, (color, name) in enumerate(zip(colors, channel_names)):
        # Calculate histograms
        hist1 = cv2.calcHist([img1], [i], None, [256], [0, 256])
        hist2 = cv2.calcHist([img2], [i], None, [256], [0, 256])
        
        # Plot
        axes[i].plot(hist1, color=color, alpha=0.7, label='Original', linewidth=2)
        axes[i].plot(hist2, color=color, alpha=0.7, label='Protected', 
                     linewidth=2, linestyle='--')
        axes[i].set_title(f'{name} Channel Histogram', fontweight='bold')
        axes[i].set_xlabel('Pixel Value')
        axes[i].set_ylabel('Frequency')
        axes[i].legend()
        axes[i].grid(alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close(fig)
    
    print(f"✅ Histogram comparison saved: {output_path}")


def generate_statistics_report(original_path, protected_path, output_path, metrics):
    """Generate detailed statistics report"""
    print("📝 Generating statistics report...")
    
    # Load images
    img1 = cv2.imread(str(original_path))
    img2 = cv2.imread(str(protected_path))
    
    if img1.shape != img2.shape:
        img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))
    
    # Compute metrics
    psnr = compute_psnr(img1, img2)
    ssim = compute_ssim_manual(cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY),
                                cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY))
    
    # Pixel-wise statistics
    diff = np.abs(img1.astype(float) - img2.astype(float))
    max_pixel_diff = diff.max()
    mean_pixel_diff = diff.mean()
    std_pixel_diff = diff.std()
    
    # File sizes
    size1 = Path(original_path).stat().st_size / 1024  # KB
    size2 = Path(protected_path).stat().st_size / 1024  # KB
    
    # Create report
    report = {
        'timestamp': datetime.now().isoformat(),
        'files': {
            'original': str(original_path),
            'protected': str(protected_path)
        },
        'quality_metrics': {
            'psnr_db': round(psnr, 2),
            'ssim': round(ssim, 4),
            'interpretation': 'Excellent' if psnr > 30 else 'Good' if psnr > 25 else 'Fair'
        },
        'perturbation_analysis': {
            'max_pixel_change': round(max_pixel_diff, 2),
            'mean_pixel_change': round(mean_pixel_diff, 2),
            'std_pixel_change': round(std_pixel_diff, 2),
            'max_perturbation': metrics['max_perturbation'],
            'mean_perturbation': metrics['mean_perturbation']
        },
        'file_info': {
            'original_size_kb': round(size1, 2),
            'protected_size_kb': round(size2, 2),
            'size_change_percent': round((size2 - size1) / size1 * 100, 2)
        },
        'dimensions': {
            'width': img1.shape[1],
            'height': img1.shape[0],
            'channels': img1.shape[2]
        },
        'protection_assessment': {
            'human_visible': 'No' if psnr > 30 else 'Slightly' if psnr > 25 else 'Yes',
            'ai_effective': 'High' if mean_pixel_diff > 5 else 'Medium' if mean_pixel_diff > 2 else 'Low',
            'recommended_use': 'Ready for sharing' if psnr > 30 else 'May need adjustment'
        }
    }
    
    # Save JSON report
    with open(output_path, 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"✅ Statistics report saved: {output_path}")
    
    # Print summary to console
    print("\n" + "="*70)
    print("📊 PROTECTION ANALYSIS SUMMARY")
    print("="*70)
    print(f"PSNR (Quality):        {psnr:.2f} dB ({report['quality_metrics']['interpretation']})")
    print(f"SSIM (Similarity):     {ssim:.4f}")
    print(f"Max Pixel Change:      {max_pixel_diff:.2f} / 255")
    print(f"Mean Pixel Change:     {mean_pixel_diff:.2f} / 255")
    print(f"Visible to Humans:     {report['protection_assessment']['human_visible']}")
    print(f"AI Protection Level:   {report['protection_assessment']['ai_effective']}")
    print(f"File Size Change:      {report['file_info']['size_change_percent']:.2f}%")
    print(f"Recommendation:        {report['protection_assessment']['recommended_use']}")
    print("="*70 + "\n")
    
    return report


def generate_side_by_side(original_path, protected_path, output_path):
    """Generate simple side-by-side comparison"""
    print("👥 Generating side-by-side comparison...")
    
    img1 = cv2.imread(str(original_path))
    img2 = cv2.imread(str(protected_path))
    
    if img1.shape != img2.shape:
        img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))
    
    img1_rgb = cv2.cvtColor(img1, cv2.COLOR_BGR2RGB)
    img2_rgb = cv2.cvtColor(img2, cv2.COLOR_BGR2RGB)
    
    fig, axes = plt.subplots(1, 2, figsize=(16, 8))
    
    axes[0].imshow(img1_rgb)
    axes[0].set_title('Original Image', fontsize=18, fontweight='bold', pad=20)
    axes[0].axis('off')
    
    axes[1].imshow(img2_rgb)
    axes[1].set_title('Protected Image', fontsize=18, fontweight='bold', pad=20)
    axes[1].axis('off')
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close(fig)
    
    print(f"✅ Side-by-side comparison saved: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description='DeepSafe Protection Analysis - Generate comprehensive visualizations',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python analyze_protection.py original.jpg protected.jpg
  python analyze_protection.py original.jpg protected.jpg --output-dir my_analysis
  python analyze_protection.py original.jpg protected.jpg --skip-histograms
        """
    )
    
    parser.add_argument('original', type=str, help='Path to original image')
    parser.add_argument('protected', type=str, help='Path to protected image')
    parser.add_argument('--output-dir', '-o', type=str, default='analysis_output',
                        help='Output directory for analysis files (default: analysis_output)')
    parser.add_argument('--skip-histograms', action='store_true',
                        help='Skip histogram generation')
    parser.add_argument('--skip-channels', action='store_true',
                        help='Skip per-channel analysis')
    
    args = parser.parse_args()
    
    # Validate inputs
    original_path = Path(args.original)
    protected_path = Path(args.protected)
    
    if not original_path.exists():
        print(f"❌ Error: Original image not found: {original_path}")
        sys.exit(1)
    
    if not protected_path.exists():
        print(f"❌ Error: Protected image not found: {protected_path}")
        sys.exit(1)
    
    # Create output directory
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print("\n" + "="*70)
    print("🛡️  DeepSafe Protection Analysis Tool")
    print("="*70)
    print(f"Original:  {original_path}")
    print(f"Protected: {protected_path}")
    print(f"Output:    {output_dir}")
    print("="*70 + "\n")
    
    # Generate all visualizations
    try:
        # 1. Heatmap (most important)
        heatmap_metrics = generate_heatmap(
            original_path, 
            protected_path,
            output_dir / 'heatmap_comparison.png'
        )
        
        # 2. Difference map
        generate_difference_map(
            original_path,
            protected_path,
            output_dir / 'difference_map.png'
        )
        
        # 3. Side-by-side
        generate_side_by_side(
            original_path,
            protected_path,
            output_dir / 'side_by_side.png'
        )
        
        # 4. Channel analysis (optional)
        if not args.skip_channels:
            generate_channel_analysis(
                original_path,
                protected_path,
                output_dir / 'channel_analysis.png'
            )
        
        # 5. Histograms (optional)
        if not args.skip_histograms:
            generate_histogram_comparison(
                original_path,
                protected_path,
                output_dir / 'histogram_comparison.png'
            )
        
        # 6. Statistics report
        report = generate_statistics_report(
            original_path,
            protected_path,
            output_dir / 'analysis_report.json',
            heatmap_metrics
        )
        
        # Success message
        print("✅ Analysis complete! Generated files:")
        print(f"   📊 {output_dir / 'heatmap_comparison.png'}")
        print(f"   🔍 {output_dir / 'difference_map.png'}")
        print(f"   👥 {output_dir / 'side_by_side.png'}")
        if not args.skip_channels:
            print(f"   🎨 {output_dir / 'channel_analysis.png'}")
        if not args.skip_histograms:
            print(f"   📈 {output_dir / 'histogram_comparison.png'}")
        print(f"   📝 {output_dir / 'analysis_report.json'}")
        
        print(f"\n🎉 All visualizations saved to: {output_dir}")
        print("\n💡 Tip: Use these images to demonstrate protection effectiveness to judges!")
        
    except Exception as e:
        print(f"\n❌ Error during analysis: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
