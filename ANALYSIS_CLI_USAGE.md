# 🚀 Quick Start: Analysis CLI Tool

## Installation

```bash
# Install required packages
pip install opencv-python numpy matplotlib
```

## Basic Usage

### Generate All Visualizations

```bash
python analyze_protection.py original.jpg protected.jpg
```

This creates an `analysis_output` folder with:
- **heatmap_comparison.png** - Most important! Show this to judges
- **difference_map.png** - 5× amplified differences
- **side_by_side.png** - Simple comparison
- **channel_analysis.png** - Per-channel breakdown
- **histogram_comparison.png** - Color distributions
- **analysis_report.json** - Detailed metrics

### Custom Output Directory

```bash
python analyze_protection.py original.jpg protected.jpg --output-dir my_demo
```

### Skip Optional Visualizations

```bash
# Skip histograms (faster)
python analyze_protection.py original.jpg protected.jpg --skip-histograms

# Skip channel analysis
python analyze_protection.py original.jpg protected.jpg --skip-channels

# Skip both
python analyze_protection.py original.jpg protected.jpg --skip-histograms --skip-channels
```

## Example Output

```
======================================================================
🛡️  DeepSafe Protection Analysis Tool
======================================================================
Original:  selfie_original.jpg
Protected: selfie_protected.jpg
Output:    analysis_output
======================================================================

📊 Generating perturbation heatmap...
✅ Heatmap saved: analysis_output\heatmap_comparison.png
🔍 Generating difference map (5× amplified)...
✅ Difference map saved: analysis_output\difference_map.png
👥 Generating side-by-side comparison...
✅ Side-by-side comparison saved: analysis_output\side_by_side.png
🎨 Generating per-channel analysis...
✅ Channel analysis saved: analysis_output\channel_analysis.png
📈 Generating histogram comparison...
✅ Histogram comparison saved: analysis_output\histogram_comparison.png
📝 Generating statistics report...

======================================================================
📊 PROTECTION ANALYSIS SUMMARY
======================================================================
PSNR (Quality):        35.82 dB (Excellent)
SSIM (Similarity):     0.9876
Max Pixel Change:      18.45 / 255
Mean Pixel Change:     3.21 / 255
Visible to Humans:     No
AI Protection Level:   High
File Size Change:      +2.3%
Recommendation:        Ready for sharing
======================================================================

✅ Analysis complete! Generated files:
   📊 analysis_output\heatmap_comparison.png
   🔍 analysis_output\difference_map.png
   👥 analysis_output\side_by_side.png
   🎨 analysis_output\channel_analysis.png
   📈 analysis_output\histogram_comparison.png
   📝 analysis_output\analysis_report.json

🎉 All visualizations saved to: analysis_output

💡 Tip: Use these images to demonstrate protection effectiveness to judges!
```

## What Each File Shows

### 📊 heatmap_comparison.png
**Most Important!**
- Left: Original image
- Middle: Protected image (looks the same!)
- Right: Heatmap (red = high perturbation, blue = low)
- Perfect for showing judges WHERE protection is applied

### 🔍 difference_map.png
- Shows pixel-level differences amplified 5×
- Makes subtle changes visible
- Good for technical explanation

### 👥 side_by_side.png
- Simple comparison
- Shows they look identical to humans
- Good for slides

### 🎨 channel_analysis.png
- Breaks down perturbations per color channel (R, G, B)
- Technical deep dive
- For advanced questions

### 📈 histogram_comparison.png
- Color distribution comparison
- Shows protection preserves overall appearance
- Statistical proof

### 📝 analysis_report.json
- All metrics in machine-readable format
- PSNR, SSIM, file sizes, dimensions
- For technical documentation

## Demo Workflow

### For Hackathon Presentation:

**Step 1: Protect Your Image**
```bash
# Use your DeepSafe web UI to protect an image
# Or use the backend directly
```

**Step 2: Generate Analysis**
```bash
python analyze_protection.py original.jpg protected.jpg --output-dir hackathon_demo
```

**Step 3: Show Judges**
1. Open `hackathon_demo/heatmap_comparison.png`
2. Point to the heatmap: "See the red areas? That's invisible AI protection"
3. Point to left and middle: "But to humans, they look identical!"

**Step 4: Explain Metrics**
```
"The PSNR is 35.8 dB - that means excellent visual quality.
Max pixel change is only 18/255 - completely invisible.
But AI sees something totally different!"
```

## Real Example

```bash
# Your protected image from DeepSafe
cd C:\Users\varik\OneDrive\Desktop\DeefSafe_conda

# Run analysis
python analyze_protection.py \
  web_ui/uploads/abc123_input.jpg \
  web_ui/protected/abc123_protected.jpg \
  --output-dir presentation_demo

# Now you have all visuals in presentation_demo/
```

## Tips

✅ **Best Visual:** The heatmap_comparison.png - always show this!
✅ **For Slides:** Use side_by_side.png
✅ **For Technical Questions:** Reference analysis_report.json
✅ **For Q&A:** Have all images ready to show

## Troubleshooting

### Error: "Module not found"
```bash
pip install opencv-python numpy matplotlib
```

### Error: "File not found"
Check paths are correct:
```bash
python analyze_protection.py path/to/original.jpg path/to/protected.jpg
```

### Error: "Images different sizes"
The tool auto-resizes, but ensure both are valid images

## Quick Demo

Want to test it quickly?

```bash
# Use any protected image from your DeepSafe output
python analyze_protection.py \
  web_ui/uploads/your_input.jpg \
  web_ui/protected/your_protected.jpg

# Check the analysis_output folder
```

---

**That's it! You now have professional visualizations to prove your protection works!** 🎉
