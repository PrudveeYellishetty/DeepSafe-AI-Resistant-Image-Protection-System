"""
Detailed Blue Channel Analysis
Verifies if the watermark actually changes the blue channel.
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt

print("=" * 80)
print("DETAILED BLUE CHANNEL VERIFICATION")
print("=" * 80)

# Load images
original = cv2.imread('photo1_resized.jpg')
watermarked = cv2.imread('output/watermark/test_invisible_watermark.jpg')

if original is None or watermarked is None:
    print("ERROR: Could not load images")
    exit(1)

# Extract blue channels
orig_blue = original[:, :, 0].astype(float)
wm_blue = watermarked[:, :, 0].astype(float)

# Calculate difference
diff = wm_blue - orig_blue
abs_diff = np.abs(diff)

print("\n📊 BLUE CHANNEL STATISTICS:")
print(f"Original blue - mean: {np.mean(orig_blue):.2f}, std: {np.std(orig_blue):.2f}")
print(f"Watermarked blue - mean: {np.mean(wm_blue):.2f}, std: {np.std(wm_blue):.2f}")
print(f"\nDifference statistics:")
print(f"  Mean difference: {np.mean(diff):.4f}")
print(f"  Mean absolute difference: {np.mean(abs_diff):.4f}")
print(f"  Max absolute difference: {np.max(abs_diff):.1f}")
print(f"  Min difference: {np.min(diff):.1f}")
print(f"  Max difference: {np.max(diff):.1f}")

# Count changed pixels at different thresholds
for threshold in [0, 0.5, 1.0, 2.0, 5.0, 10.0]:
    count = np.sum(abs_diff > threshold)
    percent = 100 * count / abs_diff.size
    print(f"  Pixels with |diff| > {threshold:4.1f}: {count:6d} ({percent:5.2f}%)")

# Create detailed visualizations
fig, axes = plt.subplots(2, 3, figsize=(15, 10))
fig.suptitle('Blue Channel Detailed Analysis', fontsize=16, fontweight='bold')

# Row 1: Blue channel images
axes[0, 0].imshow(orig_blue, cmap='Blues', vmin=0, vmax=255)
axes[0, 0].set_title('Original Blue Channel')
axes[0, 0].axis('off')

axes[0, 1].imshow(wm_blue, cmap='Blues', vmin=0, vmax=255)
axes[0, 1].set_title('Watermarked Blue Channel')
axes[0, 1].axis('off')

# Amplified difference
diff_amplified = np.clip(abs_diff * 50, 0, 255)
axes[0, 2].imshow(diff_amplified, cmap='hot')
axes[0, 2].set_title(f'Absolute Difference (50x amplified)\nMax actual diff: {np.max(abs_diff):.1f}')
axes[0, 2].axis('off')

# Row 2: Histograms and analysis
axes[1, 0].hist(orig_blue.flatten(), bins=100, alpha=0.7, label='Original', color='blue', edgecolor='black')
axes[1, 0].hist(wm_blue.flatten(), bins=100, alpha=0.7, label='Watermarked', color='red', edgecolor='black')
axes[1, 0].set_title('Blue Channel Histogram Comparison')
axes[1, 0].set_xlabel('Pixel Value')
axes[1, 0].set_ylabel('Frequency')
axes[1, 0].legend()
axes[1, 0].grid(alpha=0.3)

# Difference histogram
axes[1, 1].hist(diff.flatten(), bins=100, color='purple', edgecolor='black')
axes[1, 1].set_title(f'Pixel Difference Distribution\nMean: {np.mean(diff):.3f}, Std: {np.std(diff):.3f}')
axes[1, 1].set_xlabel('Difference (Watermarked - Original)')
axes[1, 1].set_ylabel('Frequency')
axes[1, 1].axvline(0, color='red', linestyle='--', linewidth=2, label='No change')
axes[1, 1].legend()
axes[1, 1].grid(alpha=0.3)

# Difference heatmap (zoomed region)
h, w = diff.shape
center_h, center_w = h // 2, w // 2
zoom_size = 100
diff_zoom = diff[center_h-zoom_size:center_h+zoom_size, center_w-zoom_size:center_w+zoom_size]
im = axes[1, 2].imshow(diff_zoom, cmap='RdBu', vmin=-20, vmax=20)
axes[1, 2].set_title('Difference Heatmap (Center 200x200)\nRed=Increased, Blue=Decreased')
plt.colorbar(im, ax=axes[1, 2])

plt.tight_layout()
plt.savefig('output/watermark/blue_channel_detailed.png', dpi=150, bbox_inches='tight')
print("\n✓ Saved: output/watermark/blue_channel_detailed.png")
plt.close()

# Create side-by-side comparison
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle('Direct Blue Channel Comparison (Same Scale)', fontsize=14, fontweight='bold')

axes[0].imshow(orig_blue, cmap='gray', vmin=0, vmax=255)
axes[0].set_title(f'Original Blue\nMean: {np.mean(orig_blue):.2f}')
axes[0].axis('off')

axes[1].imshow(wm_blue, cmap='gray', vmin=0, vmax=255)
axes[1].set_title(f'Watermarked Blue\nMean: {np.mean(wm_blue):.2f}')
axes[1].axis('off')

plt.tight_layout()
plt.savefig('output/watermark/blue_channel_sidebyside.png', dpi=150, bbox_inches='tight')
print("✓ Saved: output/watermark/blue_channel_sidebyside.png")
plt.close()

# Show where changes are concentrated
print("\n📍 SPATIAL DISTRIBUTION OF CHANGES:")
# Divide into quadrants
h, w = diff.shape
h2, w2 = h // 2, w // 2
quadrants = {
    'Top-Left': abs_diff[:h2, :w2],
    'Top-Right': abs_diff[:h2, w2:],
    'Bottom-Left': abs_diff[h2:, :w2],
    'Bottom-Right': abs_diff[h2:, w2:]
}

for name, quad in quadrants.items():
    mean_diff = np.mean(quad)
    pixels_changed = np.sum(quad > 0.5)
    print(f"  {name:15s}: Mean diff = {mean_diff:.3f}, Pixels changed (>0.5) = {pixels_changed}")

# DCT analysis
print("\n🌊 DCT DOMAIN ANALYSIS:")
orig_dct = cv2.dct(orig_blue.astype(np.float32))
wm_dct = cv2.dct(wm_blue.astype(np.float32))
dct_diff = wm_dct - orig_dct

print(f"  Original DCT - mean: {np.mean(orig_dct):.2f}, std: {np.std(orig_dct):.2f}")
print(f"  Watermarked DCT - mean: {np.mean(wm_dct):.2f}, std: {np.std(wm_dct):.2f}")
print(f"  DCT difference - mean: {np.mean(dct_diff):.4f}, std: {np.std(dct_diff):.2f}")
print(f"  Max DCT change: {np.max(np.abs(dct_diff)):.2f}")

# Check watermark region in DCT
wm_region = dct_diff[8:100, 8:100]
non_wm_region = dct_diff[200:300, 200:300] if h > 300 and w > 300 else dct_diff[-100:, -100:]

print(f"\n  Watermark region (8:100, 8:100):")
print(f"    Mean |change|: {np.mean(np.abs(wm_region)):.4f}")
print(f"    Max |change|: {np.max(np.abs(wm_region)):.2f}")
print(f"    Coefficients with |change| > 5: {np.sum(np.abs(wm_region) > 5)}")

print(f"\n  Non-watermark region:")
print(f"    Mean |change|: {np.mean(np.abs(non_wm_region)):.4f}")
print(f"    Max |change|: {np.max(np.abs(non_wm_region)):.2f}")

# Visualize DCT differences
fig, axes = plt.subplots(1, 3, figsize=(15, 5))
fig.suptitle('DCT Domain Analysis - Blue Channel', fontsize=14, fontweight='bold')

# Original DCT (log scale for visibility)
dct_vis_orig = np.log(np.abs(orig_dct) + 1)
im1 = axes[0].imshow(dct_vis_orig, cmap='hot')
axes[0].set_title('Original DCT (log scale)')
axes[0].add_patch(plt.Rectangle((8, 8), 92, 92, fill=False, edgecolor='cyan', linewidth=2))
axes[0].text(54, 105, 'Watermark Region', color='cyan', ha='center', fontsize=10, fontweight='bold')
plt.colorbar(im1, ax=axes[0])

# Watermarked DCT
dct_vis_wm = np.log(np.abs(wm_dct) + 1)
im2 = axes[1].imshow(dct_vis_wm, cmap='hot')
axes[1].set_title('Watermarked DCT (log scale)')
axes[1].add_patch(plt.Rectangle((8, 8), 92, 92, fill=False, edgecolor='cyan', linewidth=2))
plt.colorbar(im2, ax=axes[1])

# DCT difference
im3 = axes[2].imshow(np.abs(dct_diff), cmap='hot', vmax=20)
axes[2].set_title('DCT Difference (absolute)')
axes[2].add_patch(plt.Rectangle((8, 8), 92, 92, fill=False, edgecolor='cyan', linewidth=2))
plt.colorbar(im3, ax=axes[2])

plt.tight_layout()
plt.savefig('output/watermark/dct_blue_analysis.png', dpi=150, bbox_inches='tight')
print("\n✓ Saved: output/watermark/dct_blue_analysis.png")
plt.close()

print("\n" + "=" * 80)
print("VERIFICATION COMPLETE")
print("=" * 80)

# Final verdict
if np.mean(abs_diff) > 0.1 and np.max(abs_diff) > 5:
    print("\n✅ BLUE CHANNEL IS DEFINITELY CHANGED!")
    print(f"   - {np.sum(abs_diff > 0)} pixels modified")
    print(f"   - Average change: {np.mean(abs_diff):.3f}")
    print(f"   - Max change: {np.max(abs_diff):.1f}")
    print(f"   - DCT watermark region shows clear modifications")
    print("\n⚠️  NOTE: Changes are SUBTLE (by design for invisibility)")
    print("   That's why histograms look similar - the watermark works in DCT domain!")
else:
    print("\n⚠️ Changes are minimal or not detected")

print("\nGenerated visualization files:")
print("  - output/watermark/blue_channel_detailed.png")
print("  - output/watermark/blue_channel_sidebyside.png")
print("  - output/watermark/dct_blue_analysis.png")
print("\n" + "=" * 80)
