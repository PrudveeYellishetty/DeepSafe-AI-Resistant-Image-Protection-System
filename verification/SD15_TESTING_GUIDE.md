# Testing PhotoGuard Protection Against Stable Diffusion 1.5

## Quick Start

### Option 1: Automated Test (Easiest)

```bash
# Run the complete test suite
test_sd15_protection.bat
```

This will:
1. Protect an image with PhotoGuard
2. Install SD 1.5 dependencies
3. Test VAE reconstruction quality
4. Generate visual comparisons
5. Show if protection is working

### Option 2: Manual Python Test

```bash
# 1. Install SD 1.5 dependencies
pip install diffusers transformers accelerate

# 2. Protect an image first
python pipeline/run_photoguard.py test_images/photo1.jpg output/photoguard/photo1_protected.jpg --mode medium

# 3. Test against SD 1.5
python verification/test_sd15.py test_images/photo1.jpg output/photoguard/photo1_protected.jpg
```

### Option 3: Full Test (with img2img editing)

```bash
# WARNING: Requires 6-8GB GPU memory and takes 5-10 minutes
python verification/test_sd15.py test_images/photo1.jpg output/photoguard/photo1_protected.jpg --full
```

## Understanding the Results

### What Gets Tested

**VAE Reconstruction Test (Most Important)**
- Tests if SD 1.5's VAE encoder can properly encode/decode the image
- If the VAE struggles to reconstruct the image, SD can't edit it
- This is the CORE of how PhotoGuard protection works

**Key Metrics:**

1. **Original Reconstruction PSNR**: How well SD reconstructs the unprotected image
   - Higher is better (typically 25-35 dB)

2. **Protected Reconstruction PSNR**: How well SD reconstructs the protected image
   - Lower means protection is working!
   - If this drops by 3+ dB, protection is effective

3. **Latent Space Corruption**: How much the adversarial noise corrupts SD's latent encoding
   - Higher is better (means more disruption)

4. **Protection Strength**: Overall effectiveness percentage
   - **>20%**: EXCELLENT protection
   - **10-20%**: MODERATE protection  
   - **<10%**: LOW protection (increase epsilon)

### Example Good Result

```
Original Reconstruction PSNR:  28.45 dB
Protected Reconstruction PSNR: 24.12 dB   ← 4.33 dB drop = GOOD!
Latent Space Corruption:       0.0234
Protection Strength:           15.2%

Status: PROTECTED
```

### Example Bad Result

```
Original Reconstruction PSNR:  28.45 dB
Protected Reconstruction PSNR: 27.89 dB   ← Only 0.56 dB drop = BAD
Latent Space Corruption:       0.0012
Protection Strength:           2.0%

Status: VULNERABLE
```

## Visual Verification

After testing, check these folders:

**`output/verification/sd15_vae/vae_reconstruction_comparison.png`**
```
┌──────────────┬──────────────┐
│ Original     │ Original     │
│              │ Reconstructed│
├──────────────┼──────────────┤
│ Protected    │ Protected    │
│              │ Reconstructed│
└──────────────┴──────────────┘
```

**What to Look For:**
- Top-right (original reconstructed) should look VERY similar to top-left
- Bottom-right (protected reconstructed) should look WORSE/DISTORTED compared to bottom-left
- If bottom-right looks distorted → Protection is working! ✓

## Interpreting the Test

### Why This Test Matters

Stable Diffusion edits images through this process:
```
Input Image → VAE Encode → Latent Space → Diffusion → VAE Decode → Output
```

PhotoGuard adds imperceptible noise that:
1. Looks fine to humans
2. Corrupts the "VAE Encode" step
3. Makes the latent representation wrong
4. Causes poor reconstruction and editing

**If the VAE can't properly encode the image, SD can't edit it.**

### Protection Effectiveness Scale

| Protection Strength | Meaning | What Happens |
|-------------------|---------|--------------|
| **>25%** | Excellent | SD 1.5 will produce very poor edits |
| **15-25%** | Good | SD 1.5 edits will be degraded/artifacts |
| **10-15%** | Moderate | Some protection, visible in complex edits |
| **5-10%** | Low | Minimal protection |
| **<5%** | Ineffective | SD 1.5 works normally |

### How to Improve Protection

If protection strength is low, increase PhotoGuard settings:

**Current (medium):**
```python
epsilon = 8/255       # Protection strength
iterations = 100      # Optimization steps
```

**Stronger (high):**
```python
epsilon = 16/255      # More perturbation
iterations = 150      # More optimization
```

**Maximum (research):**
```python
epsilon = 24/255      # Maximum perturbation
iterations = 200      # Maximum optimization
```

⚠️ Higher epsilon = more visible artifacts (but still imperceptible to most humans)

## Real-World Implications

### What This Test Proves

✓ **If protection strength > 15%:**
- SD 1.5 img2img will produce degraded results
- Inpainting will fail or have artifacts  
- Style transfer will be less effective
- The image resists AI editing

✗ **If protection strength < 10%:**
- SD 1.5 can edit the image normally
- Need to increase protection settings
- Consider using ensemble attack (multiple models)

### Limitations

This test shows protection against **SD 1.5 specifically**.

**May also protect against:**
- SD 1.4, SD 2.0, SD 2.1 (similar VAE)
- Some ControlNet models
- Basic diffusion models
- Older inpainting tools

**May NOT protect against:**
- SD 3.0+ (different architecture)
- DALL-E 3 (different encoder)
- Midjourney (unknown architecture + preprocessing)
- Commercial tools with input sanitization

## Next Steps

### For Demos/Presentations
1. Run this test and show the results
2. Display the visual comparison images
3. Emphasize the PSNR degradation metric
4. Be honest: "Protects against SD 1.5 and similar models"

### For Improvement
1. Test with different epsilon values
2. Try the perceptual loss enhancement
3. Test against multiple SD versions
4. Create ensemble attack (target multiple models)

### For Research
1. Test against SD 2.1, SDXL
2. Measure transferability to other models
3. Test robustness to JPEG compression
4. Compare to other protection methods (Fawkes, Mist)

## Troubleshooting

**"Failed to load models"**
- Install: `pip install diffusers transformers accelerate`
- Requires 3-5GB download (models cached after first run)

**"CUDA out of memory"**
- Use CPU mode: `--no-gpu` flag
- Reduce image size
- Close other programs

**"Protection strength is 0%"**
- Check that protected image is actually different from original
- Verify PhotoGuard ran successfully
- Try higher epsilon in PhotoGuard config

**Test takes too long**
- Use lightweight mode (default) - only tests VAE
- Don't use `--full` flag unless needed
- VAE test is sufficient to prove protection

## Citation

If using this test in research:

```
This test evaluates adversarial protection effectiveness against
Stable Diffusion 1.5 VAE reconstruction quality, following the
methodology of PhotoGuard (MIT CSAIL, 2023) and measuring latent
space corruption as a proxy for editing resistance.
```
