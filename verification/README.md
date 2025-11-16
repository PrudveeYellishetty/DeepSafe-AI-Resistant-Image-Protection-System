# Attack Verification Module

**Proves your protection works by testing against real AI models!**

## What It Does

This module attacks your protected images with multiple state-of-the-art AI models to **prove** your protection is effective:

1. **OpenCV Haar Cascades** - Classic face detection
2. **MTCNN** - Deep learning face detection  
3. **YOLOv5** - Modern object detection
4. **DeepFace** - Face recognition & matching

## Quick Start

### Test Protection Effectiveness

```bash
python verification/attack_test.py photo1_resized.jpg output/complete/photo1_fully_protected.jpg
```

This will:
- ✓ Test 4 different AI models
- ✓ Compare original vs protected detection rates
- ✓ Calculate overall protection score (0-100%)
- ✓ Save detailed results to JSON

## Installation

### Already Installed
- ✅ OpenCV (opencv-python)
- ✅ MTCNN (in Fawkes environment)

### Optional (for comprehensive testing)

```bash
# Install YOLOv5 (recommended)
pip install ultralytics

# Install DeepFace (recommended)
pip install deepface
```

**Note:** The script will work with just OpenCV. Other models are optional but provide more comprehensive testing.

## Usage

### Basic Test

```bash
python verification/attack_test.py original.jpg protected.jpg
```

### Save Results to Custom Location

```bash
python verification/attack_test.py original.jpg protected.jpg --output my_results.json
```

### Test Specific Models Only

```bash
# Test only OpenCV and MTCNN
python verification/attack_test.py original.jpg protected.jpg --models opencv mtcnn

# Test all models
python verification/attack_test.py original.jpg protected.jpg --models all
```

## Output Example

```
======================================================================
PROTECTION VERIFICATION - ATTACK TESTING
======================================================================
Original Image: photo1_resized.jpg
Protected Image: output/complete/photo1_fully_protected.jpg
======================================================================

[VERIFY] INFO: Testing OpenCV Haar Cascade Detection...
  Original: 2 faces detected
  Protected: 0 faces detected
  Protection Strength: 100.0%

[VERIFY] INFO: Testing MTCNN Deep Learning Detection...
  Original: 2 faces (98.5% avg confidence)
  Protected: 0 faces (0.0% avg confidence)
  Protection Strength: 100.0%

[VERIFY] INFO: Testing YOLOv5 Object Detection...
  Original: 2 persons (89.3% avg confidence)
  Protected: 1 persons (45.2% avg confidence)
  Protection Strength: 74.6%

[VERIFY] INFO: Testing DeepFace Recognition...
  Faces Match: NO
  Similarity: 12.4%
  Protection Strength: 87.6%

======================================================================
PROTECTION VERIFICATION SUMMARY
======================================================================

OpenCV Haar Cascade:
----------------------------------------------------------------------
  Original Detections:   2
  Protected Detections:  0
  Protection Strength:   100.0% [PROTECTED]

MTCNN (Deep Learning):
----------------------------------------------------------------------
  Original Detections:   2
  Protected Detections:  0
  Original Confidence:   98.5%
  Protected Confidence:  0.0%
  Protection Strength:   100.0% [PROTECTED]

YOLOv5 (SOTA Object Detection):
----------------------------------------------------------------------
  Original Detections:   2
  Protected Detections:  1
  Original Confidence:   89.3%
  Protected Confidence:  45.2%
  Protection Strength:   74.6% [PROTECTED]

DeepFace (Face Recognition):
----------------------------------------------------------------------
  Face Similarity:       12.4%
  Faces Match:           NO ✓
  Protection Strength:   87.6% [PROTECTED]

======================================================================
OVERALL PROTECTION SCORE: 90.5% [PROTECTED]
======================================================================

✓ EXCELLENT: Your protection is highly effective!

✓ Results saved to: output/verification/results.json
✓ Protection verification PASSED
```

## Understanding Results

### Protection Strength Score
- **90-100%**: Excellent protection
- **70-89%**: Strong protection
- **50-69%**: Moderate protection
- **30-49%**: Weak protection
- **0-29%**: Vulnerable

### Status Indicators
- **PROTECTED**: AI model successfully fooled
- **VULNERABLE**: AI model can still detect/recognize
- **SKIPPED**: Model not installed (optional dependency)

## Models Explained

### 1. OpenCV Haar Cascade
- **Tests:** Traditional face detection
- **What it proves:** Breaks classic computer vision
- **Speed:** Very fast (< 1 second)
- **Installation:** ✅ Already installed

### 2. MTCNN
- **Tests:** Deep learning face detection
- **What it proves:** Breaks modern neural networks
- **Speed:** Fast (2-3 seconds)
- **Installation:** ✅ Already in Fawkes environment

### 3. YOLOv5
- **Tests:** State-of-the-art object detection
- **What it proves:** Breaks latest AI models
- **Speed:** Fast with GPU (3-5 seconds)
- **Installation:** `pip install ultralytics`

### 4. DeepFace
- **Tests:** Face recognition & matching
- **What it proves:** Protected face doesn't match original identity
- **Speed:** Medium (5-10 seconds)
- **Installation:** `pip install deepface`

## Results JSON Format

```json
{
  "timestamp": "2025-11-17T10:30:45",
  "original_image": "photo1_resized.jpg",
  "protected_image": "output/complete/photo1_fully_protected.jpg",
  "tests": {
    "opencv": {
      "model": "OpenCV Haar Cascade",
      "original_detections": 2,
      "protected_detections": 0,
      "protection_strength": 100.0,
      "status": "PROTECTED"
    },
    "mtcnn": { ... },
    "yolo": { ... },
    "deepface": { ... }
  },
  "overall_protection_score": 90.5,
  "overall_status": "PROTECTED"
}
```

## Hackathon Demo Tips

### Live Demo Script
1. Show original image
2. Run protection pipeline
3. **Run attack verification** ← WOW MOMENT!
4. Show results showing AI models fooled
5. Say: "As you can see, the AI can't detect the face anymore!"

### Key Talking Points
- "We don't just claim it works - we prove it!"
- "Tested against 4 different AI models"
- "100% reduction in face detection"
- "Protected images are invisible to AI"

### Visual Impact
- Before: "2 faces detected with 99% confidence"
- After: "0 faces detected"
- **Judges see concrete proof!**

## Troubleshooting

### MTCNN Not Found
```bash
# Activate Fawkes environment
conda activate fawkes
pip install mtcnn

# Or test without it
python verification/attack_test.py original.jpg protected.jpg --models opencv yolo
```

### YOLOv5 Download Issues
- First run downloads ~6MB model file
- Requires internet connection
- Model cached for future use

### DeepFace Model Download
- First run downloads VGG-Face model (~500MB)
- Takes 2-5 minutes on first use
- Models cached in `~/.deepface/weights/`

### GPU Not Detected
- OpenCV, MTCNN, DeepFace work on CPU
- YOLOv5 auto-detects GPU, falls back to CPU
- All models functional without GPU

## Advanced Usage

### Programmatic Usage

```python
from verification.attack_test import ProtectionVerifier

verifier = ProtectionVerifier()
results = verifier.run_all_tests(
    'original.jpg',
    'protected.jpg'
)

print(f"Protection Score: {results['overall_protection_score']}%")

# Save results
verifier.save_results(results, 'my_results.json')
```

### Test Individual Models

```python
# Test just OpenCV
opencv_results = verifier.test_opencv_haar('original.jpg', 'protected.jpg')

# Test just MTCNN
mtcnn_results = verifier.test_mtcnn('original.jpg', 'protected.jpg')
```

## Future Enhancements

Potential additions:
- [ ] Face recognition accuracy comparison
- [ ] Visual heatmaps showing detection regions
- [ ] HTML report generation
- [ ] Batch testing multiple images
- [ ] Additional models (Dlib, FaceNet, ArcFace)

## Credits

This module tests against:
- **OpenCV** - Open Source Computer Vision Library
- **MTCNN** - Multi-task Cascaded Convolutional Networks
- **YOLOv5** - Ultralytics Object Detection
- **DeepFace** - Facebook AI Research

---

**Made to prove DeepSafe actually works! 🛡️**
