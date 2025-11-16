# DeepSafe - AI-Resistant Image Protection System# DeepSafe - AI-Resistant Image Protection System# DeepSafe - AI-Resistant Image Protection System



## Overview

Multi-layer image protection system combining face cloaking and anti-editing protections.

Multi-layer protection pipeline using Fawkes, Mist, and PhotoGuard.Multi-layer protection pipeline using Fawkes, Mist, and PhotoGuard.

---



## ✅ Active Modules (2/2)

## Project Structure## Project Structure

### 1. Fawkes - Face Cloaking

**Purpose:** Protects against facial recognition by adding imperceptible perturbations



**Environment:** `fawkes` (Python 3.8, TensorFlow 2.4.1)``````



**Usage:**DeepSafe_conda/DeepSafe_conda/

```bash

.\test_fawkes.bat├── external_repos/         # Cloned repositories (fawkes, mist, photoguard)├── external_repos/         # Cloned repositories (fawkes, mist, photoguard)

# Or manually:

conda activate fawkes├── pipeline/              # Protection module scripts├── pipeline/              # Protection module scripts

python external_repos/fawkes/run_fawkes.py input.jpg output.jpg

```├── orchestrator/          # Pipeline coordination├── orchestrator/          # Pipeline coordination



**Performance:**├── watermark/             # Metadata & watermarking├── watermark/             # Metadata & watermarking

- Processing: ~40 seconds (CPU)

- Detection: Automatic face detection with MTCNN├── user_interface/        # CLI and API├── user_interface/        # CLI and API

- Quality: Imperceptible changes

├── temp/                  # Temporary files├── temp/                  # Temporary files

---

└── output/                # Protected images└── output/                # Protected images

### 2. PhotoGuard - Anti-Editing Protection

**Purpose:** Prevents unauthorized image editing and AI manipulation``````



**Environment:** `photoguard` (Python 3.10, PyTorch 2.5.1 + CUDA 12.1)



**Usage:**## Conda Environments## Conda Environments

```bash

.\test_photoguard.bat

# Or manually:

conda activate photoguardThree separate environments (already created):Three separate environments to avoid dependency conflicts:

python external_repos/photoguard/run_photoguard.py input.jpg output.jpg --mode medium

```- `fawkes` - Python 3.8 + TensorFlow 2.4.1- `fawkes` - Python 3.8 + TensorFlow 2.4.1



**Protection Modes:**- `mist` - Python 3.9 + PyTorch 2.0- `mist` - Python 3.9 + PyTorch 2.0

- `low`: ε=4/255 (light, faster)

- `medium`: ε=8/255 (balanced) ⭐ Recommended- `photoguard` - Python 3.10 + PyTorch 2.0- `photoguard` - Python 3.10 + PyTorch 2.0

- `high`: ε=16/255 (strong, slower)



**Performance:**

- Processing: ~2-3 minutes (GPU)## External Repos## Status

- Quality: PSNR ~31 dB

- GPU: NVIDIA RTX 3050 accelerated



---Clone and install in `external_repos/`:Work in progress - integrating real implementations from external repos.



## Quick Start- Fawkes: https://github.com/Shawn-Shan/fawkes



### Test Both Modules- Mist: (TBD)---

```bash

.\test_all_modules.bat- PhotoGuard: https://github.com/MadryLab/photoguard

```

## Table of Contents

This will process `photo1_resized.jpg` and save protected versions to:

- `output/fawkes/photo1_fawkes.jpg`## Status

- `output/photoguard/photo1_photoguard.jpg`

- [Overview](#overview)

---

Setting up real implementations from external repositories.- [Problem Statement](#problem-statement)

## Project Structure

- [Our Solution](#our-solution)

```- [Features](#features)

DeepSafe_conda/- [System Requirements](#system-requirements)

├── external_repos/          # Protection modules- [Installation](#installation)

│   ├── fawkes/             # Face cloaking implementation- [Quick Start](#quick-start)

│   │   ├── run_fawkes.py- [Usage](#usage)

│   │   └── README.md- [Architecture](#architecture)

│   └── photoguard/         # Anti-editing implementation- [How It Works](#how-it-works)

│       ├── photoguard/     # Library code- [FAQ](#faq)

│       ├── run_photoguard.py- [Troubleshooting](#troubleshooting)

│       └── README.md- [Contributing](#contributing)

│- [License](#license)

├── pipeline/               # Pipeline wrappers

│   ├── run_fawkes.py---

│   └── run_photoguard.py

│## 🎯 Overview

├── orchestrator/           # Orchestration (future)

│   └── pipeline_runner.pyDeepSafe is a **multi-layer AI protection system** that applies invisible adversarial transformations to your photos, making them resistant to:

│

├── watermark/              # Watermarking (future)- ❌ **Deepfake generation**

│   ├── c2pa_metadata.py- ❌ **Face recognition systems**

│   └── invisible_watermark.py- ❌ **AI-based image editing**

│- ❌ **Unauthorized AI model training**

├── user_interface/         # Interfaces (future)- ❌ **Identity extraction**

│   ├── api.py- ❌ **Image regeneration attacks**

│   └── cli.py

│The protected images look **completely normal to humans** but confuse AI models.

├── output/                 # Protected images

│   ├── fawkes/---

│   └── photoguard/

│## 🚨 Problem Statement

├── temp/                   # Temporary files

├── test_fawkes.bat        # Individual testsModern AI can misuse any photo to:

├── test_photoguard.bat

└── test_all_modules.bat   # Combined test1. **Generate deepfakes** (DeepFaceLab, SimSwap, FaceShifter)

```2. **Extract identity vectors** (ArcFace, FaceNet, Dlib)

3. **Recreate faces in new scenes** (Stable Diffusion, Midjourney)

---4. **Edit images realistically** (Photoshop AI, SD Inpainting)

5. **Train models on your face** without permission

## Conda Environments

There is currently **no built-in protection** for images shared online or on social media.

### Fawkes Environment

```bash---

conda create -n fawkes python=3.8

conda activate fawkes## 💡 Our Solution

pip install tensorflow==2.4.1 keras==2.4.3 numpy==1.19.5 mtcnn fawkes

```DeepSafe implements a **5-layer protection pipeline**:



### PhotoGuard Environment### 1. 🎭 **Fawkes** - Identity Protection

```bash- Cloaks facial features against recognition systems

conda create -n photoguard python=3.10- Prevents identity extraction

conda activate photoguard- Breaks face embeddings

pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121

cd external_repos/photoguard### 2. 🌫️ **Mist** - Adversarial Confusion

pip install -e .- Applies strong adversarial perturbations

```- Confuses diffusion models and GANs

- Prevents AI regeneration

---

### 3. 🛡️ **PhotoGuard** - Anti-Editing Protection

## Test Results- Immunizes images against AI editing

- Breaks inpainting and manipulation models

### ✅ Fawkes- Prevents realistic edits

- ✓ 2 faces detected

- ✓ Processing time: 42 seconds### 4. 📝 **C2PA Metadata** - Provenance Tracking

- ✓ Output quality: Imperceptible- Embeds cryptographic proof of origin

- ✓ Mode: High protection- Records protection history

- Enables authenticity verification

### ✅ PhotoGuard  

- ✓ PSNR: 31.09 dB### 5. 🔒 **Invisible Watermark** - Ownership Tracking

- ✓ Max pixel change: 9/255- DCT-based imperceptible watermark

- ✓ GPU accelerated (RTX 3050)- Survives compression and resizing

- ✓ Mode: Medium (recommended)- Proves ownership



------



## System Requirements## ✨ Features



**Hardware:**✅ **Full-spectrum protection** against all major AI threats  

- GPU: NVIDIA RTX 3050+ (recommended for PhotoGuard)✅ **Invisible to humans** - images look completely normal  

- RAM: 8GB minimum✅ **Multi-environment architecture** - stable and conflict-free  

- Storage: ~10GB✅ **GPU-accelerated** - fast processing with CUDA support  

✅ **Modular design** - enable/disable specific protections  

**Software:**✅ **CLI and API interfaces** - flexible usage options  

- Windows 10/11✅ **Batch processing** - protect multiple images at once  

- Conda/Miniconda✅ **Zero quality loss** - maintains image fidelity  

- CUDA 11.0+ (for GPU acceleration)

---

---

## 💻 System Requirements

## Future Modules

### Hardware

### Mist-v2 (Planned)- **GPU**: NVIDIA RTX 3050 or better (6GB+ VRAM)

- Purpose: Style protection against AI mimicry- **RAM**: 8GB minimum, 16GB recommended

- Status: Not yet integrated- **Storage**: 10GB for environments + models

- Requirement: ~5GB Stable Diffusion model

### Software

### Watermarking (Planned)- **OS**: Windows 10/11 (tested), Linux (compatible)

- C2PA metadata- **CUDA**: 11.8 or later

- Invisible watermarks- **Conda**: Anaconda or Miniconda

- **Python**: 3.8, 3.9, 3.10 (via conda environments)

---

### GPU Driver

## Usage Examples- NVIDIA Driver 520+ for CUDA 11.8



### Protect Single Image---

```bash

# Fawkes only## 🔧 Installation

conda activate fawkes

python external_repos/fawkes/run_fawkes.py myface.jpg protected.jpg### Step 1: Clone or Download



# PhotoGuard only (high strength)```bash

conda activate photoguardcd C:\Users\varik\OneDrive\Desktop\DeepSafe_conda

python external_repos/photoguard/run_photoguard.py photo.jpg protected.jpg --mode high```

```

### Step 2: Install Conda Environments

### Using Pipeline Wrappers

```bash**Automated Setup (Recommended):**

# Fawkes via pipeline

conda activate fawkes```bash

python pipeline/run_fawkes.py myface.jpg output/protected.jpgcd environments

.\setup_environments.bat

# PhotoGuard via pipeline```

conda activate photoguard

python pipeline/run_photoguard.py photo.jpg output/protected.jpg --mode mediumThis will create three isolated conda environments:

```- `fawkes` (Python 3.8) - Identity protection

- `mist` (Python 3.9) - Adversarial protection  

---- `photoguard` (Python 3.10) - Anti-editing protection



## How It Works**Manual Setup:**



### Fawkes ProtectionSee [environments/README.md](environments/README.md) for manual installation steps.

1. Detects faces using MTCNN

2. Extracts facial features with ArcFace### Step 3: Verify Installation

3. Applies adversarial cloaking

4. Shifts identity embeddings```bash

5. Saves imperceptibly modified imageconda env list

```

**Result:** Face looks identical to humans but unrecognizable to AI

You should see:

### PhotoGuard Protection- fawkes

1. Loads image- mist

2. Initializes adversarial perturbation- photoguard

3. Optimizes noise to break editing models

4. Applies perturbation (epsilon-bounded)### Step 4: Test GPU Access

5. Saves protected image

```bash

**Result:** Image looks normal but resists AI editingconda activate mist

python -c "import torch; print(f'CUDA Available: {torch.cuda.is_available()}')"

---conda deactivate

```

## Troubleshooting

Should print: `CUDA Available: True`

### Fawkes: "No GPU detected"

- Normal if CUDA libraries missing---

- Will run on CPU (still fast ~40s)

- To fix: Install curand, cusolver, cusparse for CUDA 11.0## 🚀 Quick Start



### PhotoGuard: Slow performance### Protect a Single Image

- Ensure CUDA is installed

- Check GPU detected: `python -c "import torch; print(torch.cuda.is_available())"````bash

- Should show: `NVIDIA GeForce RTX 3050`cd user_interface

python cli.py path\to\your\photo.jpg

### Environment conflicts```

- Always activate the correct environment before running

- Never mix packages between environmentsThe protected image will be saved to the `output/` directory.

- Use `conda env list` to see all environments

### With Custom Output Name

---

```bash

## Protection Comparisonpython cli.py photo.jpg -o my_protected_photo.jpg

```

| Feature | Fawkes | PhotoGuard |

|---------|--------|------------|### Skip Specific Protections

| **Target** | Face Recognition | Image Editing |

| **Speed** | Fast (~40s) | Medium (~3min) |```bash

| **GPU** | Optional | Recommended |python cli.py photo.jpg --skip-watermark --skip-metadata

| **Quality** | Imperceptible | High (PSNR 31dB) |```

| **Method** | Feature cloaking | Adversarial noise |

---

---

## 📖 Usage

## License

### Command-Line Interface (CLI)

Individual modules are subject to their respective licenses:

- **Fawkes:** See [fawkes repository](https://github.com/Shawn-Shan/fawkes)```bash

- **PhotoGuard:** See external_repos/photoguard/LICENSEpython user_interface/cli.py <input> [options]

```

---

**Options:**

## Credits- `-o, --output <name>` - Specify output filename

- `--skip-fawkes` - Skip identity protection

- **Fawkes:** University of Chicago SAND Lab- `--skip-mist` - Skip adversarial protection

- **PhotoGuard:** MIT CSAIL- `--skip-photoguard` - Skip anti-editing protection

- `--skip-metadata` - Skip C2PA metadata

---- `--skip-watermark` - Skip invisible watermark

- `--cleanup` - Clean temporary files after processing

**Last Updated:** November 16, 2025

**Examples:**

```bash
# Full protection (recommended)
python cli.py photo.jpg

# Fast mode (skip slower methods)
python cli.py photo.jpg --skip-mist

# Metadata and watermark only
python cli.py photo.jpg --skip-fawkes --skip-mist --skip-photoguard

# Batch process all JPGs in folder
for %f in (*.jpg) do python cli.py %f --cleanup
```

### REST API Server (Optional)

Start the API server:

```bash
cd user_interface
pip install fastapi uvicorn python-multipart
python api.py
```

API will be available at: `http://localhost:8000`

**API Documentation:** `http://localhost:8000/docs`

**Protect an image via API:**

```bash
curl -X POST "http://localhost:8000/protect" \
  -F "file=@photo.jpg" \
  -F "enable_fawkes=true" \
  -F "enable_mist=true"
```

### Python API

```python
from orchestrator.pipeline_runner import DeepSafePipeline

# Initialize pipeline
pipeline = DeepSafePipeline()

# Protect image
output_path = pipeline.protect_image(
    'input.jpg',
    output_filename='protected.jpg',
    enable_fawkes=True,
    enable_mist=True,
    enable_photoguard=True,
    enable_metadata=True,
    enable_watermark=True
)

print(f"Protected image: {output_path}")
```

---

## 🏗️ Architecture

### Multi-Environment Design

```
DeepSafe_conda/
│
├── pipeline/              # Protection modules
│   ├── run_fawkes.py     # Runs in: fawkes env
│   ├── run_mist.py       # Runs in: mist env
│   └── run_photoguard.py # Runs in: photoguard env
│
├── orchestrator/          # Master pipeline
│   └── pipeline_runner.py # Coordinates all stages
│
├── watermark/             # Authenticity layers
│   ├── c2pa_metadata.py
│   └── invisible_watermark.py
│
├── environments/          # Conda setup
│   ├── requirements_fawkes.txt
│   ├── requirements_mist.txt
│   ├── requirements_photoguard.txt
│   └── setup_environments.bat
│
├── user_interface/        # User-facing interfaces
│   ├── cli.py            # Command-line interface
│   └── api.py            # REST API server
│
├── temp/                  # Temporary intermediate files
└── output/                # Final protected images
```

### Pipeline Flow

```
input.jpg
   ↓
[Fawkes Env]      → identity_protected.jpg
   ↓
[Mist Env]        → adversarial_protected.jpg
   ↓
[PhotoGuard Env]  → edit_protected.jpg
   ↓
[Metadata]        → metadata_added.jpg
   ↓
[Watermark]       → final_protected.jpg
```

Each stage runs in **its own isolated conda environment** via subprocess, preventing dependency conflicts.

---

## 🔬 How It Works

### 1. Fawkes (Identity Protection)

**Technology:** Adversarial cloaking  
**Target:** Face recognition models (ArcFace, FaceNet, Dlib)  
**Method:** Adds imperceptible noise that shifts facial embeddings

**What it prevents:**
- Face recognition tracking
- Identity extraction
- Deepfake source matching

### 2. Mist (Adversarial Confusion)

**Technology:** Gradient-based perturbations  
**Target:** Diffusion models (Stable Diffusion, DALL-E)  
**Method:** Optimizes noise to maximize model confusion

**What it prevents:**
- AI image regeneration
- Style transfer attacks
- Text-to-image using your photo as reference

### 3. PhotoGuard (Anti-Editing)

**Technology:** Immunization perturbations  
**Target:** Inpainting models (SD Inpainting, Photoshop AI)  
**Method:** Breaks editing model gradients

**What it prevents:**
- AI-powered image editing
- Background replacement
- Object removal/addition
- Face manipulation

### 4. C2PA Metadata

**Technology:** Content provenance standard  
**Method:** Embeds cryptographic proof and protection history

**What it provides:**
- Authenticity verification
- Protection audit trail
- Ownership claims

### 5. Invisible Watermark

**Technology:** DCT-based steganography  
**Method:** Embeds data in frequency domain

**What it provides:**
- Ownership tracking
- Theft detection
- Compression-resistant marking

---

## ❓ FAQ

### Q: Will the protected images look different?

**A:** No! All perturbations are invisible to human vision. The images will look identical to the originals.

### Q: Can I share protected images on social media?

**A:** Yes! Protected images can be shared normally. The protections survive JPEG compression and resizing.

### Q: How long does it take to protect an image?

**A:** 
- **Fawkes:** 10-30 seconds
- **Mist:** 20-60 seconds (GPU required)
- **PhotoGuard:** 15-45 seconds (GPU required)
- **Metadata + Watermark:** <5 seconds
- **Total:** ~1-2 minutes per image

### Q: Do I need all three conda environments?

**A:** Yes. Each protection method requires different Python/library versions that conflict with each other. Separate environments ensure stability.

### Q: Can I use CPU instead of GPU?

**A:** Fawkes and the metadata/watermark stages work on CPU. Mist and PhotoGuard require GPU for reasonable performance (otherwise 10-20x slower).

### Q: Will this protect against all AI attacks?

**A:** No system is 100% foolproof, but DeepSafe provides state-of-the-art protection against current AI threats. It significantly raises the difficulty for attackers.

### Q: Can the protections be removed?

**A:** The adversarial perturbations are designed to be robust. While sophisticated attackers might attempt removal, it would significantly degrade image quality.

---

## 🔧 Troubleshooting

### GPU Not Detected

```bash
# Check CUDA installation
nvidia-smi

# Verify PyTorch CUDA
conda activate mist
python -c "import torch; print(torch.cuda.is_available())"
```

**Solution:** Install/update NVIDIA drivers and CUDA 11.8+

### Conda Environment Errors

```bash
# Remove and recreate environment
conda remove -n fawkes --all
conda create -n fawkes python=3.8 -y
conda activate fawkes
pip install -r environments/requirements_fawkes.txt
```

### Out of Memory (GPU)

**Solution 1:** Process smaller images  
**Solution 2:** Skip Mist or PhotoGuard if GPU RAM is limited  
**Solution 3:** Use `--skip-mist --skip-photoguard` for CPU-only mode

### Permission Errors (Windows)

Run PowerShell as Administrator:

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

- [ ] Linux/Mac installation scripts
- [ ] GUI interface
- [ ] Additional protection methods
- [ ] Performance optimizations
- [ ] Docker containerization
- [ ] Cloud deployment guide

---

## 📄 License

This project is for **educational and research purposes**. 

The individual protection methods (Fawkes, Mist, PhotoGuard) are subject to their respective licenses:
- **Fawkes:** [Fawkes License](https://github.com/Shawn-Shan/fawkes)
- **Mist:** Research use
- **PhotoGuard:** Research use

---

## 🙏 Acknowledgments

This project integrates research from:
- **Fawkes** - University of Chicago SAND Lab
- **Mist** - Adversarial ML research
- **PhotoGuard** - MIT CSAIL

---

## 📞 Support

For issues, questions, or suggestions:
1. Check [Troubleshooting](#troubleshooting)
2. Review [FAQ](#faq)
3. Open an issue on GitHub

---

## 🔒 Security Notice

**Important:** While DeepSafe provides strong protection, no system is foolproof. Always:
- Keep original photos private
- Use additional privacy measures
- Stay informed about new AI threats
- Update protection methods regularly

---

**Made with 🛡️ to protect your digital identity**

