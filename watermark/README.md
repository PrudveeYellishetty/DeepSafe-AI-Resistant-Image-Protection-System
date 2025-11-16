# Watermarking Module

## Overview
This module provides two types of watermarking for image protection and authenticity:

1. **Invisible Watermark** - DCT-based steganographic watermark for ownership tracking
2. **C2PA Metadata** - Content provenance and authenticity metadata

---

## Features

### Invisible Watermark
- ✓ DCT-based embedding (frequency domain)
- ✓ Invisible to human eye
- ✓ Survives JPEG compression
- ✓ Embeds up to 500 bits of data
- ✓ Adjustable strength (5-15)
- ✓ Embedded in blue channel (least perceptible)

### C2PA Metadata
- ✓ Industry standard format
- ✓ Records protection history
- ✓ Timestamps and creator info
- ✓ Cryptographic claims
- ✓ PNG embedded / JPEG sidecar

---

## Installation

```bash
cd watermark
.\install_dependencies.bat
```

This installs:
- opencv-python (DCT transforms)
- Pillow (image handling)
- numpy (array operations)

---

## Usage

### Quick Test
```bash
.\test_watermark.bat
```

### Individual Modules

**Invisible Watermark Only:**
```bash
python watermark\invisible_watermark.py input.jpg output.jpg --text "Your Name" --strength 10
```

**C2PA Metadata Only:**
```bash
python watermark\c2pa_metadata.py input.jpg output.jpg --methods Fawkes PhotoGuard --creator "Your Name"
```

**Both Combined:**
```bash
python watermark\apply_watermark.py input.jpg output.jpg --text "Your Text" --methods Fawkes PhotoGuard
```

### Complete Protection Pipeline
```bash
.\test_complete_protection.bat
```

This applies:
1. Fawkes (face cloaking)
2. PhotoGuard (anti-editing)
3. Watermarking (invisible + C2PA)

---

## Parameters

### Invisible Watermark

**--text** (string)
- Text to embed in watermark
- Default: "DeepSafe Protected"
- Limit: ~60 characters (500 bits)

**--strength** (float)
- Watermark strength
- Range: 5-15
- Default: 10
- Higher = more robust but slightly more visible

### C2PA Metadata

**--methods** (list)
- Protection methods applied
- Example: `--methods Fawkes PhotoGuard Watermark`
- Recorded in metadata

**--creator** (string)
- Creator/author name
- Default: "DeepSafe AI Protection System"
- Recorded in C2PA claims

---

## How It Works

### Invisible Watermark Process

1. **Text to Binary**: Convert watermark text to binary bits
2. **DCT Transform**: Apply Discrete Cosine Transform to blue channel
3. **Embed Bits**: Modify mid-frequency DCT coefficients
   - Bit 1: Increase coefficient by strength
   - Bit 0: Decrease coefficient by strength
4. **Inverse DCT**: Transform back to spatial domain
5. **Save**: Output watermarked image

**Why DCT?**
- Same transform used in JPEG compression
- Mid-frequency embedding survives compression
- Invisible to human vision system

### C2PA Metadata

Creates JSON metadata with:
```json
{
  "c2pa_version": "1.0",
  "created": "2025-11-16T22:00:00",
  "creator": "Your Name",
  "protection": {
    "methods": ["Fawkes", "PhotoGuard", "Watermark"],
    "timestamp": "2025-11-16T22:00:00"
  },
  "claims": {
    "identity_protected": true,
    "edit_protected": true,
    "watermarked": true
  }
}
```

**Storage:**
- PNG: Embedded in PNG metadata chunks
- JPEG: Saved as `*_metadata.json` sidecar file

---

## Output Files

### Watermarked Image
- Same format as input (JPG/PNG)
- Quality preserved (95% JPEG quality)
- Visually identical to original

### Metadata Sidecar (JPEG only)
- `<filename>_metadata.json`
- Human-readable JSON
- Contains full C2PA claims

---

## Verification

### Check Metadata (JPEG)
```bash
type output\watermark\photo1_watermarked_metadata.json
```

### Check Metadata (PNG)
```python
from PIL import Image
img = Image.open('watermarked.png')
print(img.info.get('C2PA'))
```

### Compare Images
```python
import cv2
import numpy as np

original = cv2.imread('original.jpg')
watermarked = cv2.imread('watermarked.jpg')

# Calculate difference
diff = cv2.absdiff(original, watermarked)
max_diff = np.max(diff)

print(f"Max pixel difference: {max_diff}")  # Should be small (< 20)
```

---

## Integration with Pipeline

### Standalone
```bash
python watermark\apply_watermark.py input.jpg output.jpg
```

### After Fawkes
```bash
conda activate fawkes
python external_repos\fawkes\run_fawkes.py input.jpg temp.jpg
python watermark\apply_watermark.py temp.jpg output.jpg --methods Fawkes
```

### After PhotoGuard
```bash
conda activate photoguard
python external_repos\photoguard\run_photoguard.py input.jpg temp.jpg
python watermark\apply_watermark.py temp.jpg output.jpg --methods PhotoGuard
```

### Complete Pipeline
See `test_complete_protection.bat` for full example

---

## Technical Details

### Invisible Watermark

**Algorithm:** DCT-based spread spectrum
**Channel:** Blue (least perceptually important)
**Frequency:** Mid-range DCT coefficients (8-100 pixels)
**Block Size:** 8x8 DCT blocks
**Capacity:** 500 bits (~62 characters)
**Robustness:** Survives JPEG compression, mild cropping

### C2PA Metadata

**Standard:** Coalition for Content Provenance and Authenticity
**Format:** JSON-LD
**Hash:** SHA-256 (for integrity)
**Version:** 1.0 (simplified implementation)

---

## Limitations

### Invisible Watermark
- Not robust against heavy compression (< 70% JPEG quality)
- Can be removed by aggressive filtering
- Detection requires original watermark text

### C2PA Metadata
- JPEG sidecar can be deleted (not embedded in pixels)
- PNG metadata can be stripped
- No cryptographic signing (simplified version)

---

## Future Enhancements

- [ ] Watermark detection/extraction tool
- [ ] Full C2PA signing with private keys
- [ ] Robust watermarking (survives more attacks)
- [ ] Batch processing
- [ ] GUI interface

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'cv2'"
```bash
pip install opencv-python
```

### "Watermark too weak / not visible"
Increase strength:
```bash
python watermark\apply_watermark.py input.jpg output.jpg --strength 15
```

### "Watermark visible in image"
Decrease strength:
```bash
python watermark\apply_watermark.py input.jpg output.jpg --strength 5
```

### "Metadata file not created"
Normal for PNG files (embedded in image)
JPEG creates sidecar JSON file

---

## Examples

### Basic Usage
```bash
# Simple watermark
python watermark\apply_watermark.py photo.jpg protected.jpg

# Custom text
python watermark\apply_watermark.py photo.jpg protected.jpg --text "Copyright 2025"

# After protection
python watermark\apply_watermark.py protected_by_fawkes.jpg final.jpg --methods Fawkes PhotoGuard
```

### Batch Processing
```batch
for %%f in (*.jpg) do (
    python watermark\apply_watermark.py "%%f" "output\%%f" --text "Your Name"
)
```

---

## License

Part of DeepSafe AI Protection System

---

**Last Updated:** November 16, 2025
