# Fawkes Implementation

## Overview
Fawkes is a privacy tool that adds imperceptible perturbations to images to protect against facial recognition systems. It "cloaks" faces by making subtle changes that fool AI models while remaining invisible to humans.

## Conda Environment
- **Name**: `fawkes`
- **Python**: 3.8
- **Location**: `external_repos/fawkes/`

## Dependencies
- TensorFlow 2.4.1
- Keras 2.4.3
- NumPy 1.19.5
- MTCNN (face detection)
- Pillow >= 7.0.0
- fawkes (PyPI package)

## Installation
```bash
# Activate the fawkes conda environment
conda activate fawkes

# Install Fawkes and dependencies
pip install fawkes
```

## Usage

### 1. Test Installation
```bash
conda activate fawkes
python test_fawkes.py
```

### 2. Protect Single Image (Simple)
```bash
conda activate fawkes
python run_fawkes_simple.py photo.jpg mid
```

### 3. Protect Single Image (Full)
```bash
conda activate fawkes
python run_fawkes.py input.jpg output.jpg --mode high
```

### 4. From Pipeline Orchestrator
The main pipeline automatically runs this in the fawkes environment:
```bash
conda run -n fawkes python external_repos/fawkes/run_fawkes.py input.jpg output.jpg --mode high
```

## Protection Modes
- **low**: Minimal protection, fastest (subtle changes)
- **mid**: Moderate protection (recommended for most uses)
- **high**: Strong protection (default)
- **ultra**: Maximum protection (slowest, most aggressive)

## How It Works
1. **Face Detection**: Detects faces using MTCNN
2. **Feature Extraction**: Uses ArcFace to extract facial features
3. **Cloaking**: Applies adversarial perturbations optimized to mislead facial recognition
4. **Output**: Saves protected image with `_cloaked` suffix

## API Example
```python
from fawkes.protection import Fawkes

# Initialize
protector = Fawkes(
    feature_extractor='arcface',
    gpu='-1',  # CPU mode, use '0' for GPU
    batch_size=1
)

# Protect image
protector.run_protection(
    image_paths=['photo.jpg'],
    mode='high',
    th=0.008  # Perturbation threshold
)

# Output will be: photo_cloaked.jpg
```

## Batch Processing
```python
# Process multiple images
image_list = ['photo1.jpg', 'photo2.jpg', 'photo3.jpg']

protector = Fawkes(
    feature_extractor='arcface',
    gpu='0',  # Use GPU for batch
    batch_size=4
)

protector.run_protection(
    image_paths=image_list,
    mode='mid',
    th=0.008
)
```

## Files
- `run_fawkes.py` - Main implementation with full features
- `run_fawkes_simple.py` - Simplified version for testing
- `test_fawkes.py` - Installation verification tests
- `README.md` - This file

## Performance
- **CPU**: ~5-10 seconds per face
- **GPU**: ~1-3 seconds per face
- Batch processing speeds up multiple images

## Limitations
1. Requires faces to be clearly visible
2. Works best on frontal faces
3. May not work on already-protected images
4. Protection is model-specific (targets modern FR systems)

## Troubleshooting

### Import Error
```
ModuleNotFoundError: No module named 'fawkes'
```
**Solution**: 
```bash
conda activate fawkes
pip install fawkes
```

### TensorFlow Version Error
```
ModuleNotFoundError: No module named 'tensorflow.compat'
```
**Solution**: Install exact version:
```bash
pip install tensorflow==2.4.1 keras==2.4.3
```

### No Faces Detected
- Ensure faces are clearly visible
- Try higher resolution images
- Check face is frontal (not profile view)

## References
- Fawkes Repository: https://github.com/Shawn-Shan/fawkes
- Research Paper: "Fawkes: Protecting Privacy against Unauthorized Deep Learning Models"
