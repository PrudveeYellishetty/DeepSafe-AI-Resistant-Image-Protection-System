"""
Face Recognition Attack Test
Tests if Fawkes successfully breaks face recognition (identity matching)

This is the CORRECT test for Fawkes protection!
"""

import os
import sys
import cv2
import numpy as np
from PIL import Image
import logging
from typing import Dict, Tuple

logging.basicConfig(
    level=logging.INFO,
    format='[RECOGNITION-TEST] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)


def test_face_recognition_deepface(original_path: str, protected_path: str) -> Dict:
    """
    Test if protected face matches original identity.
    This is what Fawkes is designed to prevent!
    
    Args:
        original_path: Original unprotected image
        protected_path: Fawkes-protected image
        
    Returns:
        Recognition test results
    """
    logger.info("=" * 70)
    logger.info("FAWKES PROTECTION TEST - Face Recognition Attack")
    logger.info("=" * 70)
    logger.info(f"Original Image: {original_path}")
    logger.info(f"Protected Image: {protected_path}")
    logger.info("")
    
    try:
        from deepface import DeepFace
        
        logger.info("Testing face recognition with DeepFace...")
        logger.info("Question: Does the protected face match the original identity?")
        logger.info("")
        
        # Test if faces match (Fawkes should make this fail)
        result = DeepFace.verify(
            img1_path=original_path,
            img2_path=protected_path,
            model_name='VGG-Face',
            enforce_detection=False
        )
        
        matched = result['verified']
        distance = result['distance']
        threshold = result['threshold']
        
        # Calculate similarity percentage
        if threshold > 0:
            similarity = max(0, (1 - distance / threshold) * 100)
        else:
            similarity = 0
        
        # Protection strength (lower similarity = better)
        protection_strength = max(0, 100 - similarity)
        
        logger.info("Results:")
        logger.info("-" * 70)
        logger.info(f"  Identity Match: {'YES ⚠️ VULNERABLE' if matched else 'NO ✓ PROTECTED'}")
        logger.info(f"  Similarity Score: {similarity:.1f}%")
        logger.info(f"  Distance: {distance:.4f} (threshold: {threshold:.4f})")
        logger.info(f"  Protection Strength: {protection_strength:.1f}%")
        logger.info("")
        
        if matched:
            logger.warning("⚠️ WARNING: Protected face still matches original identity!")
            logger.warning("   Fawkes protection may not be strong enough.")
            status = "VULNERABLE"
        else:
            logger.info("✓ SUCCESS: Protected face does NOT match original identity!")
            logger.info("  Fawkes successfully broke face recognition!")
            status = "PROTECTED"
        
        return {
            "model": "DeepFace VGG-Face",
            "test_type": "Face Recognition (Identity Matching)",
            "faces_match": matched,
            "similarity_percentage": round(similarity, 2),
            "protection_strength": round(protection_strength, 2),
            "status": status,
            "distance": round(distance, 4),
            "threshold": round(threshold, 4),
            "explanation": "Fawkes protects identity, not detection"
        }
        
    except ImportError:
        logger.error("DeepFace not installed!")
        logger.error("Install with: pip install deepface")
        return {
            "error": "DeepFace not installed",
            "install_command": "pip install deepface"
        }
    except Exception as e:
        logger.error(f"Recognition test failed: {e}")
        import traceback
        traceback.print_exc()
        return {"error": str(e)}


def test_face_recognition_facenet(original_path: str, protected_path: str) -> Dict:
    """
    Alternative test using FaceNet model.
    
    Args:
        original_path: Original image
        protected_path: Protected image
        
    Returns:
        Recognition results
    """
    try:
        from deepface import DeepFace
        
        logger.info("Testing with FaceNet model...")
        
        result = DeepFace.verify(
            img1_path=original_path,
            img2_path=protected_path,
            model_name='Facenet',
            enforce_detection=False
        )
        
        matched = result['verified']
        distance = result['distance']
        similarity = max(0, (1 - distance / result['threshold']) * 100)
        protection_strength = max(0, 100 - similarity)
        
        logger.info(f"  FaceNet Match: {'YES ⚠️' if matched else 'NO ✓'}")
        logger.info(f"  Similarity: {similarity:.1f}%")
        logger.info(f"  Protection: {protection_strength:.1f}%")
        logger.info("")
        
        return {
            "model": "DeepFace FaceNet",
            "faces_match": matched,
            "similarity_percentage": round(similarity, 2),
            "protection_strength": round(protection_strength, 2),
            "status": "PROTECTED" if not matched else "VULNERABLE"
        }
        
    except Exception as e:
        logger.warning(f"FaceNet test failed: {e}")
        return {"error": str(e), "skipped": True}


def test_face_embeddings_distance(original_path: str, protected_path: str) -> Dict:
    """
    Test by comparing face embedding vectors.
    Fawkes shifts embeddings to different identities.
    
    Args:
        original_path: Original image
        protected_path: Protected image
        
    Returns:
        Embedding comparison results
    """
    try:
        from deepface import DeepFace
        
        logger.info("Computing face embeddings...")
        
        # Get embeddings
        original_embedding = DeepFace.represent(
            img_path=original_path,
            model_name='VGG-Face',
            enforce_detection=False
        )[0]['embedding']
        
        protected_embedding = DeepFace.represent(
            img_path=protected_path,
            model_name='VGG-Face',
            enforce_detection=False
        )[0]['embedding']
        
        # Calculate Euclidean distance
        distance = np.linalg.norm(
            np.array(original_embedding) - np.array(protected_embedding)
        )
        
        # Typical same-person distance: 0.2-0.4
        # Different person distance: 0.6-1.2+
        same_person_threshold = 0.5
        
        if distance < same_person_threshold:
            logger.warning(f"  Embedding Distance: {distance:.4f} (SAME PERSON)")
            status = "VULNERABLE"
            protection = 0
        else:
            logger.info(f"  Embedding Distance: {distance:.4f} (DIFFERENT PERSON ✓)")
            status = "PROTECTED"
            protection = min(100, (distance / same_person_threshold - 1) * 100)
        
        logger.info(f"  Protection Strength: {protection:.1f}%")
        logger.info("")
        
        return {
            "test_type": "Face Embedding Distance",
            "embedding_distance": round(distance, 4),
            "threshold": same_person_threshold,
            "same_person": distance < same_person_threshold,
            "protection_strength": round(protection, 2),
            "status": status
        }
        
    except Exception as e:
        logger.warning(f"Embedding test failed: {e}")
        return {"error": str(e), "skipped": True}


def main():
    """Run face recognition tests."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Test Fawkes protection against face recognition'
    )
    parser.add_argument('original', help='Original image path')
    parser.add_argument('protected', help='Protected image path')
    
    args = parser.parse_args()
    
    if not os.path.exists(args.original):
        logger.error(f"Original image not found: {args.original}")
        return 1
    
    if not os.path.exists(args.protected):
        logger.error(f"Protected image not found: {args.protected}")
        return 1
    
    # Run recognition tests
    results = {}
    
    # Test 1: VGG-Face verification
    results['vggface'] = test_face_recognition_deepface(args.original, args.protected)
    
    if "error" in results['vggface']:
        logger.error("Cannot run recognition tests without DeepFace")
        return 1
    
    # Test 2: FaceNet verification
    results['facenet'] = test_face_recognition_facenet(args.original, args.protected)
    
    # Test 3: Embedding distance
    results['embeddings'] = test_face_embeddings_distance(args.original, args.protected)
    
    # Summary
    logger.info("=" * 70)
    logger.info("SUMMARY: Fawkes Protection Effectiveness")
    logger.info("=" * 70)
    
    scores = []
    for test_name, result in results.items():
        if "protection_strength" in result:
            scores.append(result["protection_strength"])
            status = result.get("status", "UNKNOWN")
            logger.info(f"{result.get('model', test_name)}: {result['protection_strength']:.1f}% [{status}]")
    
    if scores:
        avg_score = np.mean(scores)
        logger.info("")
        logger.info("=" * 70)
        logger.info(f"OVERALL FAWKES PROTECTION: {avg_score:.1f}%")
        logger.info("=" * 70)
        
        if avg_score >= 70:
            logger.info("✓ EXCELLENT: Fawkes protection is highly effective!")
            return 0
        elif avg_score >= 40:
            logger.info("✓ GOOD: Fawkes provides moderate protection")
            return 0
        else:
            logger.warning("⚠️ WEAK: Fawkes protection needs stronger settings")
            return 1
    
    return 1


if __name__ == "__main__":
    sys.exit(main())
