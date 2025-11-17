"""
Attack Verification Module
Tests protection effectiveness against multiple AI models

This module proves your protection works by:
1. Testing face detection on original vs protected images
2. Measuring confidence scores before/after
3. Calculating overall protection effectiveness
4. Generating detailed comparison reports
"""

import os
import sys
import cv2
import numpy as np
from PIL import Image
import logging
import json
from datetime import datetime
from typing import Dict, List, Tuple, Optional

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[VERIFY] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)


class ProtectionVerifier:
    """Multi-model attack testing for protection verification."""
    
    def __init__(self):
        """Initialize all available detectors."""
        self.results = {}
        logger.info("Initializing protection verification system...")
        
    def test_opencv_haar(self, original_path: str, protected_path: str) -> Dict:
        """
        Test using OpenCV Haar Cascade face detection.
        
        Args:
            original_path: Path to original image
            protected_path: Path to protected image
            
        Returns:
            Dictionary with test results
        """
        logger.info("Testing OpenCV Haar Cascade Detection...")
        
        try:
            # Load detector
            cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
            detector = cv2.CascadeClassifier(cascade_path)
            
            # Load images
            original_img = cv2.imread(original_path)
            protected_img = cv2.imread(protected_path)
            
            if original_img is None or protected_img is None:
                logger.error("Failed to load images")
                return {"error": "Failed to load images"}
            
            # Convert to grayscale
            original_gray = cv2.cvtColor(original_img, cv2.COLOR_BGR2GRAY)
            protected_gray = cv2.cvtColor(protected_img, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            original_faces = detector.detectMultiScale(
                original_gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
            )
            
            protected_faces = detector.detectMultiScale(
                protected_gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
            )
            
            # Calculate results
            original_count = len(original_faces)
            protected_count = len(protected_faces)
            
            # Calculate protection strength (% reduction in detections)
            if original_count > 0:
                protection_strength = ((original_count - protected_count) / original_count) * 100
            else:
                protection_strength = 0
            
            results = {
                "model": "OpenCV Haar Cascade",
                "original_detections": original_count,
                "protected_detections": protected_count,
                "protection_strength": round(protection_strength, 2),
                "status": "PROTECTED" if protection_strength > 50 else "VULNERABLE",
                "original_faces": [{"x": int(x), "y": int(y), "w": int(w), "h": int(h)} 
                                  for (x, y, w, h) in original_faces],
                "protected_faces": [{"x": int(x), "y": int(y), "w": int(w), "h": int(h)} 
                                   for (x, y, w, h) in protected_faces]
            }
            
            logger.info(f"  Original: {original_count} faces detected")
            logger.info(f"  Protected: {protected_count} faces detected")
            logger.info(f"  Protection Strength: {protection_strength:.1f}%")
            
            return results
            
        except Exception as e:
            logger.error(f"OpenCV test failed: {e}")
            return {"error": str(e)}
    
    def test_mtcnn(self, original_path: str, protected_path: str) -> Dict:
        """
        Test using MTCNN face detection.
        
        Args:
            original_path: Path to original image
            protected_path: Path to protected image
            
        Returns:
            Dictionary with test results
        """
        logger.info("Testing MTCNN Deep Learning Detection...")
        
        try:
            from mtcnn import MTCNN
            
            # Initialize detector
            detector = MTCNN()
            
            # Load images
            original_img = cv2.imread(original_path)
            protected_img = cv2.imread(protected_path)
            
            if original_img is None or protected_img is None:
                logger.error("Failed to load images")
                return {"error": "Failed to load images"}
            
            # Convert BGR to RGB
            original_rgb = cv2.cvtColor(original_img, cv2.COLOR_BGR2RGB)
            protected_rgb = cv2.cvtColor(protected_img, cv2.COLOR_BGR2RGB)
            
            # Detect faces
            original_detections = detector.detect_faces(original_rgb)
            protected_detections = detector.detect_faces(protected_rgb)
            
            # Calculate average confidence
            original_conf = np.mean([d['confidence'] for d in original_detections]) * 100 if original_detections else 0
            protected_conf = np.mean([d['confidence'] for d in protected_detections]) * 100 if protected_detections else 0
            
            # Calculate protection strength
            original_count = len(original_detections)
            protected_count = len(protected_detections)
            
            if original_count > 0:
                detection_reduction = ((original_count - protected_count) / original_count) * 100
                confidence_reduction = ((original_conf - protected_conf) / original_conf) * 100 if original_conf > 0 else 0
                protection_strength = (detection_reduction + confidence_reduction) / 2
            else:
                protection_strength = 0
            
            results = {
                "model": "MTCNN (Deep Learning)",
                "original_detections": original_count,
                "protected_detections": protected_count,
                "original_confidence": round(original_conf, 2),
                "protected_confidence": round(protected_conf, 2),
                "protection_strength": round(protection_strength, 2),
                "status": "PROTECTED" if protection_strength > 50 else "VULNERABLE",
                "original_faces": [{"box": d['box'], "confidence": d['confidence']} 
                                  for d in original_detections],
                "protected_faces": [{"box": d['box'], "confidence": d['confidence']} 
                                   for d in protected_detections]
            }
            
            logger.info(f"  Original: {original_count} faces ({original_conf:.1f}% avg confidence)")
            logger.info(f"  Protected: {protected_count} faces ({protected_conf:.1f}% avg confidence)")
            logger.info(f"  Protection Strength: {protection_strength:.1f}%")
            
            return results
            
        except ImportError:
            logger.warning("MTCNN not installed. Install with: pip install mtcnn")
            return {"error": "MTCNN not installed", "skipped": True}
        except Exception as e:
            logger.error(f"MTCNN test failed: {e}")
            return {"error": str(e)}
    
    def test_yolo(self, original_path: str, protected_path: str) -> Dict:
        """
        Test using YOLOv5 object detection.
        
        Args:
            original_path: Path to original image
            protected_path: Path to protected image
            
        Returns:
            Dictionary with test results
        """
        logger.info("Testing YOLOv5 Object Detection...")
        
        try:
            from ultralytics import YOLO
            
            # Load model (will download on first use)
            model = YOLO('yolov5nu.pt')  # Nano model for speed
            
            # Run detection
            original_results = model(original_path, verbose=False)
            protected_results = model(protected_path, verbose=False)
            
            # Count person detections (class 0 in COCO)
            original_persons = sum(1 for box in original_results[0].boxes if int(box.cls[0]) == 0)
            protected_persons = sum(1 for box in protected_results[0].boxes if int(box.cls[0]) == 0)
            
            # Get confidence scores
            original_conf = [float(box.conf[0]) for box in original_results[0].boxes if int(box.cls[0]) == 0]
            protected_conf = [float(box.conf[0]) for box in protected_results[0].boxes if int(box.cls[0]) == 0]
            
            original_avg_conf = np.mean(original_conf) * 100 if original_conf else 0
            protected_avg_conf = np.mean(protected_conf) * 100 if protected_conf else 0
            
            # Calculate protection strength
            if original_persons > 0:
                detection_reduction = ((original_persons - protected_persons) / original_persons) * 100
                confidence_reduction = ((original_avg_conf - protected_avg_conf) / original_avg_conf) * 100 if original_avg_conf > 0 else 0
                protection_strength = (detection_reduction + confidence_reduction) / 2
            else:
                protection_strength = 0
            
            results = {
                "model": "YOLOv5 (SOTA Object Detection)",
                "original_detections": original_persons,
                "protected_detections": protected_persons,
                "original_confidence": round(original_avg_conf, 2),
                "protected_confidence": round(protected_avg_conf, 2),
                "protection_strength": round(protection_strength, 2),
                "status": "PROTECTED" if protection_strength > 50 else "VULNERABLE"
            }
            
            logger.info(f"  Original: {original_persons} persons ({original_avg_conf:.1f}% avg confidence)")
            logger.info(f"  Protected: {protected_persons} persons ({protected_avg_conf:.1f}% avg confidence)")
            logger.info(f"  Protection Strength: {protection_strength:.1f}%")
            
            return results
            
        except ImportError:
            logger.warning("YOLOv5 not installed. Install with: pip install ultralytics")
            return {"error": "YOLOv5 not installed", "skipped": True}
        except Exception as e:
            logger.error(f"YOLO test failed: {e}")
            return {"error": str(e)}
    
    def test_deepface(self, original_path: str, protected_path: str) -> Dict:
        """
        Test using DeepFace recognition.
        
        Args:
            original_path: Path to original image
            protected_path: Path to protected image
            
        Returns:
            Dictionary with test results
        """
        logger.info("Testing DeepFace Recognition...")
        
        try:
            from deepface import DeepFace
            
            # Test if protected face matches original
            result = DeepFace.verify(
                original_path,
                protected_path,
                enforce_detection=False,
                model_name='VGG-Face'
            )
            
            # Get similarity metrics
            is_verified = result['verified']
            distance = result['distance']
            threshold = result['threshold']
            similarity = (1 - distance / threshold) * 100 if threshold > 0 else 0
            
            # Calculate protection strength (lower similarity = better protection)
            protection_strength = max(0, 100 - similarity)
            
            results = {
                "model": "DeepFace (Face Recognition)",
                "faces_match": is_verified,
                "similarity_score": round(similarity, 2),
                "protection_strength": round(protection_strength, 2),
                "status": "PROTECTED" if not is_verified else "VULNERABLE",
                "distance": round(distance, 4),
                "threshold": round(threshold, 4)
            }
            
            logger.info(f"  Faces Match: {'YES' if is_verified else 'NO'}")
            logger.info(f"  Similarity: {similarity:.1f}%")
            logger.info(f"  Protection Strength: {protection_strength:.1f}%")
            
            return results
            
        except ImportError:
            logger.warning("DeepFace not installed. Install with: pip install deepface")
            return {"error": "DeepFace not installed", "skipped": True}
        except Exception as e:
            logger.error(f"DeepFace test failed: {e}")
            return {"error": str(e)}
    
    def run_all_tests(self, original_path: str, protected_path: str) -> Dict:
        """
        Run all available tests.
        
        Args:
            original_path: Path to original image
            protected_path: Path to protected image
            
        Returns:
            Complete test results
        """
        logger.info("=" * 70)
        logger.info("PROTECTION VERIFICATION - ATTACK TESTING")
        logger.info("=" * 70)
        logger.info(f"Original Image: {original_path}")
        logger.info(f"Protected Image: {protected_path}")
        logger.info("=" * 70)
        
        results = {
            "timestamp": datetime.now().isoformat(),
            "original_image": original_path,
            "protected_image": protected_path,
            "tests": {}
        }
        
        # Test 1: OpenCV Haar Cascade
        results["tests"]["opencv"] = self.test_opencv_haar(original_path, protected_path)
        
        # Test 2: MTCNN
        results["tests"]["mtcnn"] = self.test_mtcnn(original_path, protected_path)
        
        # Test 3: YOLOv5
        results["tests"]["yolo"] = self.test_yolo(original_path, protected_path)
        
        # Test 4: DeepFace
        results["tests"]["deepface"] = self.test_deepface(original_path, protected_path)
        
        # Calculate overall protection score
        scores = []
        for test_name, test_result in results["tests"].items():
            if "protection_strength" in test_result and "error" not in test_result:
                scores.append(test_result["protection_strength"])
        
        if scores:
            overall_score = np.mean(scores)
            results["overall_protection_score"] = round(overall_score, 2)
            results["overall_status"] = "PROTECTED" if overall_score > 60 else "PARTIALLY_PROTECTED" if overall_score > 30 else "VULNERABLE"
        else:
            results["overall_protection_score"] = 0
            results["overall_status"] = "UNKNOWN"
        
        # Print summary
        self.print_summary(results)
        
        return results
    
    def print_summary(self, results: Dict):
        """Print formatted test results summary."""
        logger.info("")
        logger.info("=" * 70)
        logger.info("PROTECTION VERIFICATION SUMMARY")
        logger.info("=" * 70)
        
        for test_name, test_result in results["tests"].items():
            if "error" in test_result:
                if test_result.get("skipped"):
                    logger.info(f"\n{test_result.get('model', test_name)}: SKIPPED (not installed)")
                else:
                    logger.info(f"\n{test_result.get('model', test_name)}: ERROR")
                continue
            
            logger.info(f"\n{test_result['model']}:")
            logger.info("-" * 70)
            
            if "original_detections" in test_result:
                logger.info(f"  Original Detections:   {test_result['original_detections']}")
                logger.info(f"  Protected Detections:  {test_result['protected_detections']}")
            
            if "original_confidence" in test_result:
                logger.info(f"  Original Confidence:   {test_result['original_confidence']:.1f}%")
                logger.info(f"  Protected Confidence:  {test_result['protected_confidence']:.1f}%")
            
            if "similarity_score" in test_result:
                logger.info(f"  Face Similarity:       {test_result['similarity_score']:.1f}%")
                logger.info(f"  Faces Match:           {'YES ⚠️' if test_result['faces_match'] else 'NO ✓'}")
            
            if "protection_strength" in test_result:
                strength = test_result['protection_strength']
                status = test_result['status']
                logger.info(f"  Protection Strength:   {strength:.1f}% [{status}]")
        
        logger.info("")
        logger.info("=" * 70)
        if "overall_protection_score" in results:
            score = results["overall_protection_score"]
            status = results["overall_status"]
            logger.info(f"OVERALL PROTECTION SCORE: {score:.1f}% [{status}]")
        logger.info("=" * 70)
        
        # Recommendations
        if results.get("overall_protection_score", 0) < 60:
            logger.warning("\n⚠️ RECOMMENDATION: Consider using stronger protection settings")
        elif results.get("overall_protection_score", 0) >= 80:
            logger.info("\n✓ EXCELLENT: Your protection is highly effective!")
    
    def save_results(self, results: Dict, output_path: str):
        """Save results to JSON file."""
        try:
            # Convert numpy types to native Python types for JSON serialization
            def convert_to_native(obj):
                if isinstance(obj, dict):
                    return {k: convert_to_native(v) for k, v in obj.items()}
                elif isinstance(obj, list):
                    return [convert_to_native(item) for item in obj]
                elif hasattr(obj, 'item'):  # numpy types
                    return obj.item()
                elif isinstance(obj, np.bool_):
                    return bool(obj)
                elif isinstance(obj, (np.integer, np.floating)):
                    return float(obj) if isinstance(obj, np.floating) else int(obj)
                else:
                    return obj
            
            results_serializable = convert_to_native(results)
            
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            with open(output_path, 'w') as f:
                json.dump(results_serializable, f, indent=2)
            logger.info(f"\n✓ Results saved to: {output_path}")
        except Exception as e:
            logger.error(f"Failed to save results: {e}")
            import traceback
            traceback.print_exc()


def main():
    """Command-line interface for attack verification."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Verify image protection by testing against AI models'
    )
    parser.add_argument(
        'original',
        type=str,
        help='Path to original (unprotected) image'
    )
    parser.add_argument(
        'protected',
        type=str,
        help='Path to protected image'
    )
    parser.add_argument(
        '--output',
        type=str,
        default='output/verification/results.json',
        help='Output path for results JSON'
    )
    parser.add_argument(
        '--models',
        type=str,
        nargs='+',
        choices=['opencv', 'mtcnn', 'yolo', 'deepface', 'all'],
        default=['all'],
        help='Models to test (default: all)'
    )
    
    args = parser.parse_args()
    
    # Verify inputs exist
    if not os.path.exists(args.original):
        logger.error(f"Original image not found: {args.original}")
        return 1
    
    if not os.path.exists(args.protected):
        logger.error(f"Protected image not found: {args.protected}")
        return 1
    
    # Run verification
    verifier = ProtectionVerifier()
    results = verifier.run_all_tests(args.original, args.protected)
    
    # Save results
    verifier.save_results(results, args.output)
    
    # Return exit code based on protection status
    if results.get("overall_protection_score", 0) >= 60:
        logger.info("\n✓ Protection verification PASSED")
        return 0
    else:
        logger.warning("\n⚠️ Protection verification FAILED - improve protection settings")
        return 1


if __name__ == "__main__":
    sys.exit(main())
