"""
Ownership Proof System
Simple ownership verification using DCT signatures.
"""

import os
import json
import hashlib
import cv2
import numpy as np
from pathlib import Path
from datetime import datetime
from typing import Dict, Optional

# Add project root to path
import sys
sys.path.insert(0, os.path.dirname(__file__))

from watermark.invisible_watermark import detect_invisible_watermark


class OwnershipProofSystem:
    """
    Simple ownership proof system using DCT signatures.
    """
    
    def __init__(self, db_path: str = "ownership_database.json"):
        """Initialize ownership proof system."""
        self.db_path = db_path
        self.db = self._load_database()
    
    def _load_database(self):
        """Load ownership database."""
        if os.path.exists(self.db_path):
            with open(self.db_path, 'r') as f:
                return json.load(f)
        return {'watermarks': {}}
    
    def _save_database(self):
        """Save ownership database."""
        with open(self.db_path, 'w') as f:
            json.dump(self.db, f, indent=2)
    
    def _calculate_image_hash(self, image_path: str) -> str:
        """Calculate SHA256 hash of image file."""
        with open(image_path, 'rb') as f:
            return hashlib.sha256(f.read()).hexdigest()
    
    def _extract_dct_signature(self, image_path: str, original_path: Optional[str] = None) -> Dict:
        """Extract DCT signature from watermarked image."""
        img = cv2.imread(image_path)
        if img is None:
            return None
        
        # Extract blue channel DCT
        blue = img[:, :, 0].astype(np.float32)
        dct = cv2.dct(blue)
        
        # Extract signature from watermark region
        signature_region = dct[8:200:4, 8:200:4]
        
        # Calculate statistics (fingerprint)
        signature = {
            'mean': float(np.mean(signature_region)),
            'std': float(np.std(signature_region)),
            'mean_abs': float(np.mean(np.abs(signature_region))),
            'max': float(np.max(signature_region)),
            'min': float(np.min(signature_region)),
            'positive_ratio': float(np.sum(signature_region > 0) / signature_region.size),
            'region_shape': [int(x) for x in signature_region.shape]
        }
        
        # If we have original, calculate difference signature
        if original_path and os.path.exists(original_path):
            orig = cv2.imread(original_path)
            if orig is not None:
                orig_blue = orig[:, :, 0].astype(np.float32)
                orig_dct = cv2.dct(orig_blue)
                orig_region = orig_dct[8:200:4, 8:200:4]
                
                diff = signature_region - orig_region
                signature['diff_mean'] = float(np.mean(diff))
                signature['diff_std'] = float(np.std(diff))
                signature['diff_mean_abs'] = float(np.mean(np.abs(diff)))
                signature['has_original'] = True
            else:
                signature['has_original'] = False
        else:
            signature['has_original'] = False
        
        return signature
    
    def register_watermarked_image(
        self,
        original_path: str,
        watermarked_path: str,
        owner_name: str,
        metadata: Optional[Dict] = None
    ) -> str:
        """
        Register a watermarked image for ownership proof.
        
        Args:
            original_path: Path to original image
            watermarked_path: Path to watermarked image
            owner_name: Owner name
            metadata: Additional metadata
            
        Returns:
            Registration ID
        """
        # Calculate hashes
        original_hash = self._calculate_image_hash(original_path)
        watermarked_hash = self._calculate_image_hash(watermarked_path)
        
        # Extract DCT signature
        signature = self._extract_dct_signature(watermarked_path, original_path)
        
        # Detect watermark
        detection_result = detect_invisible_watermark(watermarked_path, original_path)
        
        # Create registration record
        registration_id = hashlib.sha256(
            f"{watermarked_hash}{owner_name}{datetime.now().isoformat()}".encode()
        ).hexdigest()[:16]
        
        record = {
            'registration_id': registration_id,
            'owner': owner_name,
            'registered_at': datetime.now().isoformat(),
            'original_hash': original_hash,
            'watermarked_hash': watermarked_hash,
            'dct_signature': signature,
            'signal_confidence': float(detection_result['signal_confidence']),
            'original_filename': os.path.basename(original_path),
            'watermarked_filename': os.path.basename(watermarked_path),
            'metadata': metadata or {}
        }
        
        # Save to database
        self.db['watermarks'][registration_id] = record
        self._save_database()
        
        return registration_id
    
    def verify_ownership(self, image_path: str) -> Dict:
        """
        Verify ownership of an image.
        
        Args:
            image_path: Path to image to verify
            
        Returns:
            Verification result dict
        """
        # Calculate hash
        image_hash = self._calculate_image_hash(image_path)
        
        # Check if exact file is registered
        for reg_id, record in self.db['watermarks'].items():
            if record['watermarked_hash'] == image_hash:
                return {
                    'verified': True,
                    'match_type': 'exact',
                    'owner': record['owner'],
                    'registration_id': record['registration_id'],
                    'registered_at': record['registered_at'],
                    'confidence': 100.0
                }
        
        # Check DCT signature similarity
        test_signature = self._extract_dct_signature(image_path)
        if test_signature is None:
            return {'verified': False, 'reason': 'Cannot read image'}
        
        matches = []
        for reg_id, record in self.db['watermarks'].items():
            reg_sig = record['dct_signature']
            similarity = self._calculate_signature_similarity(test_signature, reg_sig)
            
            if similarity > 0.7:  # 70% threshold
                matches.append({
                    'registration_id': reg_id,
                    'owner': record['owner'],
                    'similarity': similarity,
                    'registered_at': record['registered_at']
                })
        
        # Sort by similarity
        matches.sort(key=lambda x: x['similarity'], reverse=True)
        
        if matches:
            best_match = matches[0]
            return {
                'verified': True,
                'match_type': 'signature',
                'owner': best_match['owner'],
                'registration_id': best_match['registration_id'],
                'confidence': best_match['similarity'] * 100,
                'registered_at': best_match['registered_at']
            }
        
        # Check if has watermark signal
        detection = detect_invisible_watermark(image_path)
        return {
            'verified': False,
            'reason': 'Not registered',
            'has_watermark_signal': detection['signal_confidence'] > 20
        }
    
    def _calculate_signature_similarity(self, sig1: Dict, sig2: Dict) -> float:
        """Calculate similarity between two DCT signatures."""
        metrics = ['mean', 'std', 'mean_abs', 'positive_ratio']
        
        if sig1.get('has_original') and sig2.get('has_original'):
            metrics.extend(['diff_mean', 'diff_std', 'diff_mean_abs'])
        
        similarities = []
        for metric in metrics:
            if metric in sig1 and metric in sig2:
                v1, v2 = sig1[metric], sig2[metric]
                
                if v1 == 0 and v2 == 0:
                    sim = 1.0
                elif v1 == 0 or v2 == 0:
                    sim = 0.0
                else:
                    diff = abs(v1 - v2)
                    avg = (abs(v1) + abs(v2)) / 2
                    sim = max(0, 1 - (diff / avg))
                
                similarities.append(sim)
        
        return float(np.mean(similarities)) if similarities else 0.0


if __name__ == "__main__":
    print("Ownership Proof System")
    print("Use QUICK_OWNERSHIP_PROOF.py or verify_ownership.py for command-line access")
