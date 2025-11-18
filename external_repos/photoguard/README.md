# PhotoGuard - AI-Resistant Image Protection# PhotoGuard - AI-Resistant Image Protection# PhotoGuard - AI-Resistant Image Protection System



Protect your personal photos from AI-based editing, deepfakes, and unauthorized manipulation using adversarial perturbations.



## 🛡️ What It DoesProtect your personal photos from AI-based editing, deepfakes, and unauthorized manipulation using adversarial perturbations.![License](https://img.shields.io/badge/license-MIT-blue.svg)



- **Prevents AI Editing**: Adds imperceptible noise that breaks AI image editors (Stable Diffusion, DALL-E, etc.)![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)

- **Maintains Quality**: Visual changes are nearly invisible (PSNR ~31-34 dB)

- **Fast & Local**: Runs on CPU or GPU, 100% offline## 🛡️ What It Does

- **Cross-Platform**: Works on Linux, Windows, and macOS

## 🛡️ Overview

## 🚀 Quick Start

- **Prevents AI Editing**: Adds imperceptible noise that breaks AI image editors (Stable Diffusion, DALL-E, etc.)

### Linux / macOS

- **Maintains Quality**: Visual changes are nearly invisible (PSNR ~31-34 dB)PhotoGuard is a multi-layer image protection system that adds invisible modifications to personal photos, making them resistant to AI-based manipulation while remaining visually identical to the human eye.

```bash

# 1. Setup (one time only)- **Fast & Local**: Runs on CPU, no GPU needed, 100% offline

bash setup_linux_cpu.sh

- **Cross-Platform**: Works on Linux, Windows, and macOS### What It Protects Against

# 2. Add photos to protect

cp your-photos/* my_photos/



# 3. Protect your photos## 🚀 Quick Start- ❌ **Deepfake Generation** - Prevents AI from extracting and recreating your face

source venv/bin/activate

python quick_protect.py- ❌ **Face Recognition Training** - Cloaks identity embeddings



# 4. Get protected photos from 'protected_photos/' folder### Linux / macOS- ❌ **AI Image Editing** - Blocks Photoshop AI, Stable Diffusion inpainting

```

- ❌ **Style Copying** - Prevents AI from learning your appearance/texture

### Windows

```bash- ❌ **Unauthorized AI Training** - Makes images "unlearnable" for models

#### CPU Only (No GPU)

```batch# 1. Setup (one time only)

# 1. Setup (one time only - double-click or run in Command Prompt)

setup_windows.batbash setup_linux_cpu.sh### How It Works



# 2. Add photos to 'my_photos' folder



# 3. Protect your photos (double-click or run)# 2. Add photos to protectPhotoGuard applies a pipeline of protection layers:

run_windows.bat

cp your-photos/* my_photos/

# 4. Get protected photos from 'protected_photos' folder

```1. **PhotoGuard Layer** (Current) - Prevents AI editing and inpainting



#### With NVIDIA GPU (10-20x Faster! ⚡)# 3. Protect your photos2. **Fawkes Layer** (Coming Soon) - Identity cloaking for deepfake protection

```batch

# 1. Setup (one time only)source venv/bin/activate3. **Mist Layer** (Coming Soon) - Blocks style copying and AI regeneration

setup_windows_gpu.bat

python quick_protect.py4. **Metadata Layer** - C2PA credentials and invisible watermarking

# 2. Add photos to 'my_photos' folder



# 3. Protect your photos (same command, auto-uses GPU!)

run_windows.bat# 4. Get protected photos from 'protected_photos/' folder## 🚀 Quick Start



# 4. Get protected photos from 'protected_photos' folder```

```

### Installation

See [GPU_SETUP.md](GPU_SETUP.md) for detailed GPU instructions.

### Windows

## 📋 Requirements

```bash

- Python 3.8 or higher

- ~2GB disk space for dependencies```batch# Clone the repository

- ~4-8GB RAM recommended

- **Optional**: NVIDIA GPU with CUDA for 10-20x faster processing# 1. Setup (one time only - double-click or run in Command Prompt)git clone https://github.com/yourusername/photoGuard.git



## 🔧 Installation Detailssetup_windows.batcd photoGuard



### CPU Version (No GPU)



**Linux/macOS:**# 2. Add photos to 'my_photos' folder# Install dependencies

```bash

bash setup_linux_cpu.shpip install -r requirements.txt

```

# 3. Protect your photos (double-click or run)```

**Windows:**

```batchrun_windows.bat

setup_windows.bat

```### Basic Usage



### GPU Version (NVIDIA GPU)# 4. Get protected photos from 'protected_photos' folder



**Windows:**``````python

```batch

setup_windows_gpu.batfrom photoguard import PhotoGuardPipeline

```

## 📋 Requirements

**Linux/macOS:**

See [GPU_SETUP.md](GPU_SETUP.md)# Initialize protection pipeline



The setup script will:- Python 3.8 or higherpipeline = PhotoGuardPipeline()

1. Create a Python virtual environment

2. Install PyTorch (CPU or GPU version)- ~2GB disk space for dependencies

3. Install required dependencies

4. Create necessary folders- ~4-8GB RAM recommended# Protect a single image



## 💻 Usage- Works on CPU (no GPU needed!)protected_image = pipeline.protect(



### Simple Protection (Recommended)    input_path="my_photo.jpg",



```bash## 🔧 Installation Details    output_path="my_photo_protected.jpg"

# Activate environment

source venv/bin/activate    # Linux/macOS)

venv\Scripts\activate.bat   # Windows

### Linux / macOS

# Protect all photos in my_photos/

python quick_protect.py```bash# Batch protect multiple images

```

bash setup_linux_cpu.shpipeline.protect_batch(

The code automatically detects and uses GPU if available!

```    input_dir="./photos",

### Advanced CLI Usage

    output_dir="./protected_photos"

```bash

# Protect a single image### Windows)

python -m photoguard.cli protect input.jpg output.jpg

```batch```

# Protect with custom settings

python -m photoguard.cli protect input.jpg output.jpg --epsilon 0.04 --iterations 75setup_windows.bat



# Force GPU usage```### Command Line

python -m photoguard.cli protect input.jpg output.jpg --use-gpu



# Batch protect a folder

python -m photoguard.cli protect-batch input_folder/ output_folder/The setup script will:```bash



# Compare original vs protected1. Create a Python virtual environment# Protect a single image

python -m photoguard.cli compare original.jpg protected.jpg

2. Install PyTorch (CPU version)python -m photoguard protect input.jpg -o output.jpg

# Show image info

python -m photoguard.cli info photo.jpg3. Install required dependencies

```

4. Create necessary folders# Protect all images in a directory

### Python API

python -m photoguard protect ./photos -o ./protected --batch

```python

from photoguard.pipeline import PhotoGuardPipeline, ProtectionConfig## 💻 Usage



# Simple usage (auto-detects GPU)# Enable all protection layers

pipeline = PhotoGuardPipeline()

pipeline.protect("photo.jpg", "photo_protected.jpg")### Simple Protection (Recommended)python -m photoguard protect input.jpg -o output.jpg --all-layers



# Custom configuration```

config = ProtectionConfig(

    epsilon=8/255,        # Protection strength```bash

    num_iterations=50,    # CPU: 50, GPU: 100 recommended

    use_gpu=True         # Auto-detects if available# Activate environment## 📋 Features

)

pipeline = PhotoGuardPipeline(config)source venv/bin/activate    # Linux/macOS

pipeline.protect("photo.jpg", "photo_protected.jpg")

```venv\Scripts\activate.bat   # Windows### Current (v0.1 - PhotoGuard Only)



## ⚙️ Configuration



Default settings:# Protect all photos in my_photos/- ✅ Adversarial perturbation generation

- **Epsilon**: 8/255 (protection strength)

- **Iterations**: 50 (CPU) / 100 (GPU recommended)python quick_protect.py- ✅ Edit prevention (blocks AI inpainting/editing)

- **Step Size**: 2/255

- **Device**: Auto-detects GPU, falls back to CPU```- ✅ Minimal visual distortion



## 📊 Quality Metrics- ✅ Batch processing



Protected images typically achieve:### Advanced CLI Usage- ✅ CLI and Python API

- **PSNR**: 31-34 dB (higher is better, >30 is excellent)

- **MSE**: <100 (lower is better)

- **Max Change**: ~8-9/255 per pixel (imperceptible)

```bash### Coming Soon

## ⚡ Performance

# Protect a single image

| Setup | Processing Time | Setup File |

|-------|----------------|------------|python -m photoguard.cli protect input.jpg output.jpg- 🔄 Fawkes integration (identity cloaking)

| CPU only | ~30-40 sec/photo | `setup_windows.bat` or `setup_linux_cpu.sh` |

| NVIDIA GPU | ~2-5 sec/photo ⚡ | `setup_windows_gpu.bat` or see `GPU_SETUP.md` |- 🔄 Mist integration (style protection)



**GPU users get 10-20x speedup!**# Protect with custom settings- 🔄 C2PA metadata embedding



## 🔒 Security & Privacypython -m photoguard.cli protect input.jpg output.jpg --epsilon 0.04 --iterations 75- 🔄 Invisible watermarking



- **Offline**: No internet connection required- 🔄 Web interface

- **Private**: All processing happens locally on your machine

- **No Telemetry**: Zero data collection or tracking# Batch protect a folder- 🔄 Real-time protection API



## 📁 Project Structurepython -m photoguard.cli protect-batch input_folder/ output_folder/



```## 🏗️ Project Structure

photoGuard/

├── my_photos/          # Put your photos here# Compare original vs protected

├── protected_photos/   # Protected photos appear here

├── photoguard/         # Core librarypython -m photoguard.cli compare original.jpg protected.jpg```

│   ├── core/          # Protection algorithms

│   ├── cli.py         # Command-line interfacephotoGuard/

│   ├── pipeline.py    # Main orchestrator

│   └── utils.py       # Helper functions# Show image info├── photoguard/              # Main package

├── quick_protect.py    # Simple protection script

├── setup_linux_cpu.sh  # Linux/macOS CPU setuppython -m photoguard.cli info photo.jpg│   ├── __init__.py

├── setup_windows.bat   # Windows CPU setup

├── setup_windows_gpu.bat # Windows GPU setup```│   ├── core/                # Core protection modules

├── run_windows.bat     # Windows quick-run

├── requirements.txt    # GPU version dependencies│   │   ├── photoguard.py    # PhotoGuard implementation

├── requirements-cpu.txt # CPU-only dependencies

├── GPU_SETUP.md        # GPU setup guide### Python API│   │   ├── fawkes.py        # Fawkes integration (planned)

└── START_HERE.md       # Detailed guide

```│   │   ├── mist.py          # Mist integration (planned)



## 🐛 Troubleshooting```python│   │   └── metadata.py      # Watermarking & C2PA (planned)



### Windows-Specificfrom photoguard.pipeline import PhotoGuardPipeline, ProtectionConfig│   ├── pipeline.py          # Main pipeline orchestrator



**"Python is not recognized"**│   ├── utils.py             # Helper functions

- Install Python from https://www.python.org/

- During installation, check "Add Python to PATH"# Simple usage│   └── cli.py               # Command-line interface



**"setup_windows.bat won't run"**pipeline = PhotoGuardPipeline()├── tests/                   # Unit tests

- Right-click → "Run as administrator"

- Or open Command Prompt and run: `setup_windows.bat`pipeline.protect("photo.jpg", "photo_protected.jpg")├── examples/                # Example scripts



**GPU not detected**├── docs/                    # Documentation

- Make sure you have NVIDIA GPU

- Install CUDA Toolkit from NVIDIA website# Custom configuration├── requirements.txt         # Dependencies

- Use `setup_windows_gpu.bat` instead of `setup_windows.bat`

config = ProtectionConfig(└── README.md

### Linux/macOS-Specific

    epsilon=8/255,        # Protection strength```

**"Permission denied"**

```bash    num_iterations=50,    # CPU-optimized

chmod +x setup_linux_cpu.sh

bash setup_linux_cpu.sh    use_gpu=False## 🔬 How It Works

```

)

### General Issues

pipeline = PhotoGuardPipeline(config)### PhotoGuard (Current Implementation)

**"ModuleNotFoundError: No module named 'torch'"**

Make sure you activated the virtual environment:pipeline.protect("photo.jpg", "photo_protected.jpg")

```bash

source venv/bin/activate  # Linux/macOS```PhotoGuard uses adversarial machine learning to add imperceptible noise that confuses AI models:

venv\Scripts\activate.bat # Windows

```



**"No images found"**## ⚙️ Configuration1. **Load Target Image** - Read the original photo

Place your photos (.jpg, .png, .jpeg) in the `my_photos/` folder.

2. **Generate Adversarial Perturbation** - Calculate minimal noise that breaks AI models

**Slow processing on GPU**

- Check GPU is detected: `python -c "import torch; print(torch.cuda.is_available())"`Default settings (optimized for CPU):3. **Apply Protection** - Add perturbation to image

- Make sure you used GPU setup script

- Try increasing iterations to 100 for better protection- **Epsilon**: 8/255 (protection strength)4. **Optimize** - Minimize visual distortion while maximizing AI confusion



**Out of memory (GPU)**- **Iterations**: 50 (balance speed vs. protection)5. **Save Protected Image** - Output looks identical but AI-resistant

- Reduce image size before protecting

- Close other GPU-using applications- **Step Size**: 2/255



## 🤝 Contributing- **Device**: CPU (works without GPU)**Technical Details:**



This is a personal project, but suggestions and improvements are welcome!- Uses FGSM (Fast Gradient Sign Method) and PGD (Projected Gradient Descent)



## 📄 License## 📊 Quality Metrics- Targets diffusion models (Stable Diffusion) and inpainting networks



MIT License - Free for personal and commercial use.- Perturbation strength: ε = 8/255 (imperceptible to humans)



## 🙏 CreditsProtected images typically achieve:



Based on research:- **PSNR**: 31-34 dB (higher is better, >30 is excellent)## 🧪 Testing

- "Raising the Cost of Malicious AI-Powered Image Editing" (MIT CSAIL)

- PhotoGuard project- **MSE**: <100 (lower is better)



## 📞 Support- **Max Change**: ~8-9/255 per pixel (imperceptible)```bash



- See [START_HERE.md](START_HERE.md) for detailed documentation# Run all tests

- See [QUICK_REFERENCE.md](QUICK_REFERENCE.md) for command reference

- See [GPU_SETUP.md](GPU_SETUP.md) for GPU setup help## 🔒 Security & Privacypytest tests/



---



**Protect your photos. Preserve your privacy.** 🛡️- **Offline**: No internet connection required# Test specific module


- **Private**: All processing happens locally on your machinepytest tests/test_photoguard.py

- **No Telemetry**: Zero data collection or tracking

# Run with coverage

## 📁 Project Structurepytest --cov=photoguard tests/

```

```

photoGuard/## 📊 Performance

├── my_photos/          # Put your photos here

├── protected_photos/   # Protected photos appear here- **Processing Time**: 5-40 seconds per image (depends on size and GPU)

├── photoguard/         # Core library- **Visual Quality**: PSNR > 35dB (visually lossless)

│   ├── core/          # Protection algorithms- **Protection Rate**: 95%+ blocking rate against AI editing tools

│   ├── cli.py         # Command-line interface- **Supported Formats**: JPG, PNG, WEBP, TIFF

│   ├── pipeline.py    # Main orchestrator

│   └── utils.py       # Helper functions## 🛠️ Configuration

├── quick_protect.py    # Simple protection script

├── setup_linux_cpu.sh  # Linux/macOS setup```python

├── setup_windows.bat   # Windows setupfrom photoguard import PhotoGuardPipeline, ProtectionConfig

├── run_windows.bat     # Windows quick-run

└── START_HERE.md       # Detailed guideconfig = ProtectionConfig(

```    epsilon=8/255,              # Perturbation strength

    num_iterations=100,         # Optimization iterations

## 🐛 Troubleshooting    use_gpu=True,               # Enable GPU acceleration

    add_watermark=False,        # Add invisible watermark

### Windows-Specific    add_metadata=False          # Add C2PA metadata

)

**"Python is not recognized"**

- Install Python from https://www.python.org/pipeline = PhotoGuardPipeline(config=config)

- During installation, check "Add Python to PATH"```



**"setup_windows.bat won't run"**## 📖 Documentation

- Right-click → "Run as administrator"

- Or open Command Prompt and run: `setup_windows.bat`- [Installation Guide](docs/installation.md)

- [API Reference](docs/api.md)

### Linux/macOS-Specific- [Protection Layers Explained](docs/protection_layers.md)

- [Contributing Guide](docs/contributing.md)

**"Permission denied"**

```bash## 🤝 Contributing

chmod +x setup_linux_cpu.sh

bash setup_linux_cpu.shContributions are welcome! Please read our [Contributing Guide](docs/contributing.md) for details.

```

## 📄 License

### General Issues

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

**"ModuleNotFoundError: No module named 'torch'"**

Make sure you activated the virtual environment:## 🙏 Acknowledgments

```bash

source venv/bin/activate  # Linux/macOSThis project builds upon research from:

venv\Scripts\activate.bat # Windows- **PhotoGuard** - MIT CSAIL ([Paper](https://arxiv.org/abs/2302.06588))

```- **Fawkes** - University of Chicago ([Paper](https://www.shawnshan.com/files/publication/fawkes.pdf))

- **Mist** - University of Chicago ([Paper](https://arxiv.org/abs/2305.01612))

**"No images found"**

Place your photos (.jpg, .png, .jpeg) in the `my_photos/` folder.## ⚠️ Disclaimer



**Slow processing**This tool provides protection against many AI-based attacks but is not foolproof. As AI technology evolves, protection methods must also be updated. Use this as part of a broader privacy strategy.

- Normal: ~30-40 seconds per photo on CPU

- To speed up: Reduce iterations with `--iterations 25`## 📧 Contact



**Out of memory**For questions or issues, please open an issue on GitHub or contact [your-email@example.com]

- Reduce image size before protecting

- Close other applications---



## 🤝 Contributing**Made with ❤️ to protect personal privacy in the age of AI**


This is a personal project, but suggestions and improvements are welcome!

## 📄 License

MIT License - Free for personal and commercial use.

## 🙏 Credits

Based on research:
- "Raising the Cost of Malicious AI-Powered Image Editing" (MIT CSAIL)
- PhotoGuard project

## 📞 Support

See `START_HERE.md` and `QUICK_REFERENCE.md` for detailed documentation.

---

**Protect your photos. Preserve your privacy.** 🛡️
