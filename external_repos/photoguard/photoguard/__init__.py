"""
PhotoGuard - AI-Resistant Image Protection System

A multi-layer protection system that makes personal photos resistant to
AI-based manipulation, deepfakes, and unauthorized training.
"""

__version__ = "0.1.0"
__author__ = "PhotoGuard Team"
__license__ = "MIT"

from photoguard.pipeline import PhotoGuardPipeline, ProtectionConfig
from photoguard.core.photoguard import PhotoGuardProtector

__all__ = [
    "PhotoGuardPipeline",
    "ProtectionConfig",
    "PhotoGuardProtector",
]
