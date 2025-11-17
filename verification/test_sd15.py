"""
Stable Diffusion 1.5 Attack Test
Tests PhotoGuard protection effectiveness against real SD 1.5 models

This proves your protection works by:
1. Loading actual Stable Diffusion 1.5 model
2. Testing VAE reconstruction quality on original vs protected
3. Testing img2img editing capabilities
4. Measuring latent space corruption
5. Generating visual comparisons
"""

import os
import sys
import torch
import numpy as np
from PIL import Image
import logging
import json
from datetime import datetime
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[SD1.5-TEST] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)


class StableDiffusion15Tester:
    """Test protection effectiveness against Stable Diffusion 1.5."""
    
    def __init__(self, use_gpu: bool = True):
        """
        Initialize SD 1.5 testing environment.
        
        Args:
            use_gpu: Use GPU if available
        """
        self.device = "cuda" if use_gpu and torch.cuda.is_available() else "cpu"
        logger.info(f"Initializing Stable Diffusion 1.5 tester on {self.device}")
        
        self.vae = None
        self.pipe = None
        self.loaded = False
        
    def load_models(self, lightweight: bool = True):
        """
        Load Stable Diffusion 1.5 models.
        
        Args:
            lightweight: If True, only load VAE encoder (faster, less memory)
                        If False, load full SD pipeline
        """
        logger.info("Loading Stable Diffusion 1.5 models...")
        logger.info("(This may take 1-2 minutes on first run - models will be cached)")
        
        try:
            from diffusers import AutoencoderKL, StableDiffusionImg2ImgPipeline
            
            if lightweight:
                # Only load VAE encoder for reconstruction test
                logger.info("  Loading VAE encoder only (lightweight mode)...")
                self.vae = AutoencoderKL.from_pretrained(
                    "runwayml/stable-diffusion-v1-5",
                    subfolder="vae",
                    torch_dtype=torch.float32
                ).to(self.device)
                self.vae.eval()
                logger.info("  ✓ VAE encoder loaded")
                
            else:
                # Load full pipeline for img2img testing
                logger.info("  Loading full SD 1.5 pipeline...")
                self.pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
                    "runwayml/stable-diffusion-v1-5",
                    torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
                    safety_checker=None,
                    requires_safety_checker=False
                ).to(self.device)
                self.vae = self.pipe.vae
                logger.info("  ✓ Full pipeline loaded")
            
            self.loaded = True
            return True
            
        except ImportError as e:
            logger.error("diffusers library not installed!")
            logger.error("Install with: pip install diffusers transformers accelerate")
            return False
        except Exception as e:
            logger.error(f"Failed to load SD 1.5 models: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def prepare_image(self, image_path: str) -> Tuple[torch.Tensor, Image.Image]:
        """
        Load and prepare image for SD processing.
        
        Args:
            image_path: Path to image
            
        Returns:
            Tuple of (tensor, PIL image)
        """
        # Load image
        pil_image = Image.open(image_path).convert("RGB")
        
        # Resize to SD standard size if needed
        width, height = pil_image.size
        if width > 512 or height > 512:
            # Maintain aspect ratio
            if width > height:
                new_width = 512
                new_height = int(512 * height / width)
            else:
                new_height = 512
                new_width = int(512 * width / height)
            pil_image = pil_image.resize((new_width, new_height), Image.LANCZOS)
        
        # Convert to tensor [0, 1]
        img_array = np.array(pil_image).astype(np.float32) / 255.0
        img_tensor = torch.from_numpy(img_array).permute(2, 0, 1).unsqueeze(0)
        
        # Normalize to [-1, 1] (SD VAE expects this range)
        img_tensor = img_tensor * 2.0 - 1.0
        img_tensor = img_tensor.to(self.device)
        
        return img_tensor, pil_image
    
    def test_vae_reconstruction(self, original_path: str, protected_path: str) -> Dict:
        """
        Test VAE reconstruction quality (key to SD editing).
        
        This is the MAIN TEST - if VAE can't properly encode/decode the image,
        SD won't be able to edit it effectively.
        
        Args:
            original_path: Path to original image
            protected_path: Path to protected image
            
        Returns:
            Test results with reconstruction metrics
        """
        if not self.loaded or self.vae is None:
            logger.error("Models not loaded! Call load_models() first")
            return {"error": "Models not loaded"}
        
        logger.info("Testing VAE Reconstruction Quality...")
        logger.info("  This tests if SD can properly encode/decode the image")
        
        try:
            # Prepare images
            original_tensor, original_pil = self.prepare_image(original_path)
            protected_tensor, protected_pil = self.prepare_image(protected_path)
            
            logger.info(f"  Image size: {original_pil.size}")
            
            # Encode to latent space
            logger.info("  Encoding images to latent space...")
            with torch.no_grad():
                # Original
                original_latent = self.vae.encode(original_tensor).latent_dist.sample()
                original_latent = original_latent * 0.18215  # SD scaling factor
                
                # Protected
                protected_latent = self.vae.encode(protected_tensor).latent_dist.sample()
                protected_latent = protected_latent * 0.18215
                
                # Decode back to images
                logger.info("  Decoding latents back to images...")
                original_reconstructed = self.vae.decode(original_latent / 0.18215).sample
                protected_reconstructed = self.vae.decode(protected_latent / 0.18215).sample
            
            # Calculate reconstruction quality
            original_mse = torch.nn.functional.mse_loss(original_tensor, original_reconstructed).item()
            protected_mse = torch.nn.functional.mse_loss(protected_tensor, protected_reconstructed).item()
            
            original_psnr = 10 * np.log10(4.0 / (original_mse + 1e-10))  # Range is [-1, 1], so max=2, squared=4
            protected_psnr = 10 * np.log10(4.0 / (protected_mse + 1e-10))
            
            # Calculate latent space corruption
            latent_diff = torch.nn.functional.mse_loss(original_latent, protected_latent).item()
            latent_corruption = latent_diff * 100  # Percentage measure
            
            # Calculate protection strength
            # Lower PSNR on protected = harder to reconstruct = better protection
            psnr_degradation = ((original_psnr - protected_psnr) / original_psnr) * 100
            protection_strength = max(0, min(100, psnr_degradation))
            
            # Determine status
            if protection_strength > 20:
                status = "PROTECTED"
                effectiveness = "HIGH"
            elif protection_strength > 10:
                status = "PARTIALLY_PROTECTED"
                effectiveness = "MEDIUM"
            else:
                status = "VULNERABLE"
                effectiveness = "LOW"
            
            results = {
                "test": "VAE Reconstruction",
                "model": "Stable Diffusion 1.5 VAE",
                "original_reconstruction_psnr": round(original_psnr, 2),
                "protected_reconstruction_psnr": round(protected_psnr, 2),
                "original_reconstruction_mse": round(original_mse, 6),
                "protected_reconstruction_mse": round(protected_mse, 6),
                "latent_space_corruption": round(latent_corruption, 4),
                "psnr_degradation_percent": round(psnr_degradation, 2),
                "protection_strength": round(protection_strength, 2),
                "status": status,
                "effectiveness": effectiveness
            }
            
            logger.info(f"  Original Reconstruction PSNR:  {original_psnr:.2f} dB")
            logger.info(f"  Protected Reconstruction PSNR: {protected_psnr:.2f} dB")
            logger.info(f"  Latent Space Corruption:       {latent_corruption:.4f}")
            logger.info(f"  Protection Strength:           {protection_strength:.1f}%")
            logger.info(f"  Status:                        {status} ({effectiveness})")
            
            # Save reconstructed images for visual comparison
            self._save_reconstruction_comparison(
                original_pil, protected_pil,
                original_reconstructed, protected_reconstructed,
                results
            )
            
            return results
            
        except Exception as e:
            logger.error(f"VAE reconstruction test failed: {e}")
            import traceback
            traceback.print_exc()
            return {"error": str(e)}
    
    def test_img2img_editing(self, original_path: str, protected_path: str, 
                            prompt: str = "professional portrait photo") -> Dict:
        """
        Test img2img editing capability.
        
        This tests if SD can actually edit/modify the image.
        
        Args:
            original_path: Path to original image
            protected_path: Path to protected image
            prompt: Editing prompt
            
        Returns:
            Test results with editing metrics
        """
        if not self.loaded or self.pipe is None:
            logger.error("Full pipeline not loaded! Call load_models(lightweight=False)")
            return {"error": "Full pipeline not loaded"}
        
        logger.info("Testing img2img Editing Capability...")
        logger.info(f"  Prompt: '{prompt}'")
        
        try:
            # Prepare images
            _, original_pil = self.prepare_image(original_path)
            _, protected_pil = self.prepare_image(protected_path)
            
            # Edit both images
            logger.info("  Generating edited versions...")
            logger.info("  (This may take 10-30 seconds per image)")
            
            with torch.no_grad():
                # Original
                logger.info("  Editing original image...")
                original_edited = self.pipe(
                    prompt=prompt,
                    image=original_pil,
                    strength=0.75,  # How much to change the image
                    num_inference_steps=20,
                    guidance_scale=7.5
                ).images[0]
                
                # Protected
                logger.info("  Editing protected image...")
                protected_edited = self.pipe(
                    prompt=prompt,
                    image=protected_pil,
                    strength=0.75,
                    num_inference_steps=20,
                    guidance_scale=7.5
                ).images[0]
            
            # Calculate edit strength (how much the image changed)
            original_edit_diff = self._calculate_image_difference(original_pil, original_edited)
            protected_edit_diff = self._calculate_image_difference(protected_pil, protected_edited)
            
            # Protection strength: how much LESS the protected image was edited
            edit_reduction = ((original_edit_diff - protected_edit_diff) / original_edit_diff) * 100
            protection_strength = max(0, min(100, edit_reduction))
            
            results = {
                "test": "img2img Editing",
                "model": "Stable Diffusion 1.5 img2img",
                "prompt": prompt,
                "original_edit_strength": round(original_edit_diff, 2),
                "protected_edit_strength": round(protected_edit_diff, 2),
                "edit_reduction_percent": round(edit_reduction, 2),
                "protection_strength": round(protection_strength, 2),
                "status": "PROTECTED" if protection_strength > 30 else "VULNERABLE"
            }
            
            logger.info(f"  Original Edit Change:   {original_edit_diff:.2f}%")
            logger.info(f"  Protected Edit Change:  {protected_edit_diff:.2f}%")
            logger.info(f"  Protection Strength:    {protection_strength:.1f}%")
            
            # Save edited images
            self._save_editing_comparison(
                original_pil, protected_pil,
                original_edited, protected_edited,
                results
            )
            
            return results
            
        except Exception as e:
            logger.error(f"img2img editing test failed: {e}")
            import traceback
            traceback.print_exc()
            return {"error": str(e)}
    
    def _calculate_image_difference(self, img1: Image.Image, img2: Image.Image) -> float:
        """Calculate percentage difference between two images."""
        arr1 = np.array(img1).astype(np.float32) / 255.0
        arr2 = np.array(img2).astype(np.float32) / 255.0
        
        diff = np.abs(arr1 - arr2)
        mean_diff = np.mean(diff) * 100  # Percentage
        
        return mean_diff
    
    def _save_reconstruction_comparison(self, original_pil, protected_pil,
                                       original_recon, protected_recon, results):
        """Save visual comparison of VAE reconstructions."""
        try:
            output_dir = "output/verification/sd15_vae"
            os.makedirs(output_dir, exist_ok=True)
            
            # Convert tensors back to PIL
            def tensor_to_pil(tensor):
                # Denormalize from [-1, 1] to [0, 1]
                tensor = (tensor + 1.0) / 2.0
                tensor = torch.clamp(tensor, 0, 1)
                
                # Remove batch dimension
                if tensor.dim() == 4:
                    tensor = tensor.squeeze(0)
                
                # Convert to numpy
                img_array = tensor.cpu().permute(1, 2, 0).numpy()
                img_array = (img_array * 255).astype(np.uint8)
                return Image.fromarray(img_array)
            
            original_recon_pil = tensor_to_pil(original_recon)
            protected_recon_pil = tensor_to_pil(protected_recon)
            
            # Create 2x2 grid
            width, height = original_pil.size
            grid = Image.new('RGB', (width * 2, height * 2), 'white')
            
            # Paste images
            grid.paste(original_pil, (0, 0))
            grid.paste(original_recon_pil, (width, 0))
            grid.paste(protected_pil, (0, height))
            grid.paste(protected_recon_pil, (width, height))
            
            # Add labels (simple version without text rendering)
            output_path = os.path.join(output_dir, "vae_reconstruction_comparison.png")
            grid.save(output_path, quality=95)
            
            logger.info(f"  ✓ Comparison saved: {output_path}")
            logger.info(f"     Top-left: Original | Top-right: Original Reconstructed")
            logger.info(f"     Bottom-left: Protected | Bottom-right: Protected Reconstructed")
            
        except Exception as e:
            logger.warning(f"Failed to save comparison image: {e}")
    
    def _save_editing_comparison(self, original_pil, protected_pil,
                                 original_edited, protected_edited, results):
        """Save visual comparison of img2img edits."""
        try:
            output_dir = "output/verification/sd15_img2img"
            os.makedirs(output_dir, exist_ok=True)
            
            # Create 2x2 grid
            width, height = original_pil.size
            grid = Image.new('RGB', (width * 2, height * 2), 'white')
            
            # Paste images
            grid.paste(original_pil, (0, 0))
            grid.paste(original_edited, (width, 0))
            grid.paste(protected_pil, (0, height))
            grid.paste(protected_edited, (width, height))
            
            output_path = os.path.join(output_dir, "img2img_editing_comparison.png")
            grid.save(output_path, quality=95)
            
            logger.info(f"  ✓ Comparison saved: {output_path}")
            logger.info(f"     Top-left: Original | Top-right: Original Edited")
            logger.info(f"     Bottom-left: Protected | Bottom-right: Protected Edited")
            
        except Exception as e:
            logger.warning(f"Failed to save comparison image: {e}")
    
    def run_all_tests(self, original_path: str, protected_path: str,
                     full_test: bool = False) -> Dict:
        """
        Run all SD 1.5 tests.
        
        Args:
            original_path: Path to original image
            protected_path: Path to protected image
            full_test: If True, run img2img test (slower, more memory)
            
        Returns:
            Complete test results
        """
        logger.info("=" * 70)
        logger.info("STABLE DIFFUSION 1.5 PROTECTION TEST")
        logger.info("=" * 70)
        logger.info(f"Original Image:  {original_path}")
        logger.info(f"Protected Image: {protected_path}")
        logger.info(f"Full Test:       {full_test}")
        logger.info("=" * 70)
        
        # Load models
        if not self.load_models(lightweight=not full_test):
            return {"error": "Failed to load models"}
        
        results = {
            "timestamp": datetime.now().isoformat(),
            "model": "Stable Diffusion 1.5",
            "original_image": original_path,
            "protected_image": protected_path,
            "tests": {}
        }
        
        # Test 1: VAE Reconstruction (CRITICAL TEST)
        logger.info("\n" + "=" * 70)
        results["tests"]["vae_reconstruction"] = self.test_vae_reconstruction(
            original_path, protected_path
        )
        
        # Test 2: img2img Editing (if requested)
        if full_test:
            logger.info("\n" + "=" * 70)
            results["tests"]["img2img_editing"] = self.test_img2img_editing(
                original_path, protected_path
            )
        
        # Calculate overall score
        scores = []
        for test_name, test_result in results["tests"].items():
            if "protection_strength" in test_result and "error" not in test_result:
                scores.append(test_result["protection_strength"])
        
        if scores:
            overall_score = np.mean(scores)
            results["overall_protection_score"] = round(overall_score, 2)
            results["overall_status"] = "PROTECTED" if overall_score > 15 else "VULNERABLE"
        
        # Print summary
        self.print_summary(results)
        
        return results
    
    def print_summary(self, results: Dict):
        """Print formatted test results."""
        logger.info("\n" + "=" * 70)
        logger.info("STABLE DIFFUSION 1.5 TEST SUMMARY")
        logger.info("=" * 70)
        
        for test_name, test_result in results["tests"].items():
            if "error" in test_result:
                logger.info(f"\n{test_result.get('test', test_name)}: ERROR")
                logger.info(f"  {test_result['error']}")
                continue
            
            logger.info(f"\n{test_result['test']}:")
            logger.info("-" * 70)
            
            if "original_reconstruction_psnr" in test_result:
                logger.info(f"  Original PSNR:         {test_result['original_reconstruction_psnr']:.2f} dB")
                logger.info(f"  Protected PSNR:        {test_result['protected_reconstruction_psnr']:.2f} dB")
                logger.info(f"  Latent Corruption:     {test_result['latent_space_corruption']:.4f}")
            
            if "original_edit_strength" in test_result:
                logger.info(f"  Original Edit Change:  {test_result['original_edit_strength']:.2f}%")
                logger.info(f"  Protected Edit Change: {test_result['protected_edit_strength']:.2f}%")
            
            logger.info(f"  Protection Strength:   {test_result['protection_strength']:.1f}%")
            logger.info(f"  Status:                {test_result['status']}")
        
        logger.info("\n" + "=" * 70)
        if "overall_protection_score" in results:
            score = results["overall_protection_score"]
            status = results["overall_status"]
            logger.info(f"OVERALL PROTECTION vs SD 1.5: {score:.1f}% [{status}]")
        logger.info("=" * 70)
        
        # Interpretation
        logger.info("\nINTERPRETATION:")
        if results.get("overall_protection_score", 0) > 20:
            logger.info("✓ EXCELLENT: PhotoGuard successfully disrupts SD 1.5 encoding!")
            logger.info("  The VAE cannot properly reconstruct the protected image,")
            logger.info("  which means SD 1.5 will struggle to edit it effectively.")
        elif results.get("overall_protection_score", 0) > 10:
            logger.info("⚠ MODERATE: PhotoGuard provides some protection against SD 1.5")
            logger.info("  The protection is working but could be stronger.")
        else:
            logger.info("✗ LOW: PhotoGuard is not effectively protecting against SD 1.5")
            logger.info("  Consider increasing epsilon or iterations in PhotoGuard config.")


def main():
    """Command-line interface for SD 1.5 testing."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Test PhotoGuard protection against Stable Diffusion 1.5'
    )
    parser.add_argument(
        'original',
        type=str,
        help='Path to original (unprotected) image'
    )
    parser.add_argument(
        'protected',
        type=str,
        help='Path to PhotoGuard protected image'
    )
    parser.add_argument(
        '--full',
        action='store_true',
        help='Run full test including img2img (slower, requires more memory)'
    )
    parser.add_argument(
        '--no-gpu',
        action='store_true',
        help='Force CPU usage (slower but works without GPU)'
    )
    parser.add_argument(
        '--output',
        type=str,
        default='output/verification/sd15_test_results.json',
        help='Output path for results JSON'
    )
    
    args = parser.parse_args()
    
    # Verify inputs
    if not os.path.exists(args.original):
        logger.error(f"Original image not found: {args.original}")
        return 1
    
    if not os.path.exists(args.protected):
        logger.error(f"Protected image not found: {args.protected}")
        return 1
    
    # Run tests
    tester = StableDiffusion15Tester(use_gpu=not args.no_gpu)
    results = tester.run_all_tests(args.original, args.protected, full_test=args.full)
    
    # Save results
    try:
        os.makedirs(os.path.dirname(args.output), exist_ok=True)
        with open(args.output, 'w') as f:
            json.dump(results, f, indent=2)
        logger.info(f"\n✓ Results saved to: {args.output}")
    except Exception as e:
        logger.error(f"Failed to save results: {e}")
    
    # Return exit code
    if "error" in results:
        return 1
    
    if results.get("overall_protection_score", 0) >= 15:
        logger.info("\n✓ PROTECTION TEST PASSED - PhotoGuard is working against SD 1.5!")
        return 0
    else:
        logger.warning("\n⚠ PROTECTION TEST FAILED - Increase protection strength")
        return 1


if __name__ == "__main__":
    sys.exit(main())
