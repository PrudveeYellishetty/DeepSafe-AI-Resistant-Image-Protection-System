"""
DeepSafe Lightweight Protection System
CPU-efficient, GPU-free image protection against AI manipulation

Specifically targets:
- Deepfake generation (DeepFaceLab, FaceSwap, etc.)
- Face swapping algorithms
- AI-based facial manipulation
- Facial recognition systems
"""

from .face_protection import AntiDeepfakeProtection
from .anti_edit import LightweightAntiEdit
from .enhanced_watermark import EnhancedWatermark
from .pipeline import LightweightPipeline

__version__ = "2.0.0"
__all__ = [
    "AntiDeepfakeProtection",
    "LightweightAntiEdit", 
    "EnhancedWatermark",
    "LightweightPipeline"
]
