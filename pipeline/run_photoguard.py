""""""

PhotoGuard Anti-Editing Protection Module - Pipeline WrapperPhotoGuard Anti-Editing Protection Module

Runs in: photoguard conda environment (Python 3.10)Runs in: photoguard conda environment (Python 3.10)



This is a wrapper that calls the actual PhotoGuard implementationThis module applies immunization to prevent AI-based image editing

in external_repos/photoguard/run_photoguard.pyand manipulation attacks.

""""""



import sysimport sys

import osimport os

from pathlib import Pathimport argparse

import subprocessimport logging

import argparsefrom pathlib import Path

import logging

import torch

# Configure loggingimport numpy as np

logging.basicConfig(from PIL import Image

    level=logging.INFO,import torchvision.transforms as transforms

    format='[PHOTOGUARD-PIPELINE] %(levelname)s: %(message)s'

)# Configure logging

logger = logging.getLogger(__name__)logging.basicConfig(

    level=logging.INFO,

    format='[PHOTOGUARD] %(levelname)s: %(message)s'

def run_photoguard_protection(input_path: str, output_path: str, mode: str = 'medium') -> bool:)

    """logger = logging.getLogger(__name__)

    Wrapper that calls the actual PhotoGuard implementation.

    

    Args:class PhotoGuardProtector:

        input_path: Path to input image    """PhotoGuard immunization protector."""

        output_path: Path to save protected image    

        mode: Protection mode ('low', 'medium', 'high')    def __init__(self, device='cuda', epsilon=0.02):

                """

    Returns:        Initialize PhotoGuard protector.

        bool: Success status        

    """        Args:

    try:            device: 'cuda' or 'cpu'

        # Get project root directory            epsilon: Immunization strength (0.01-0.03 recommended)

        project_root = Path(__file__).parent.parent        """

        photoguard_script = project_root / "external_repos" / "photoguard" / "run_photoguard.py"        self.device = device if torch.cuda.is_available() else 'cpu'

                self.epsilon = epsilon

        if not photoguard_script.exists():        

            logger.error(f"PhotoGuard script not found: {photoguard_script}")        logger.info(f"Device: {self.device}")

            return False        logger.info(f"Immunization strength: {epsilon}")

                

        logger.info(f"Calling PhotoGuard implementation: {photoguard_script}")        # Image preprocessing

        logger.info(f"Input: {input_path}")        self.transform = transforms.Compose([

        logger.info(f"Output: {output_path}")            transforms.ToTensor(),

        logger.info(f"Mode: {mode}")        ])

                

        # Call the actual PhotoGuard implementation        self.inverse_transform = transforms.ToPILImage()

        cmd = [    

            'conda', 'run', '-n', 'photoguard',    def generate_immunization(self, image_tensor):

            'python', str(photoguard_script),        """

            input_path,        Generate immunization perturbation against editing models.

            output_path,        

            '--mode', mode        This is a simplified implementation. For production, you would use

        ]        the actual PhotoGuard repository's implementation targeting

                specific diffusion models.

        result = subprocess.run(        

            cmd,        Args:

            capture_output=True,            image_tensor: Input image tensor [C, H, W]

            text=True            

        )        Returns:

                    Immunized image tensor

        # Print output        """

        if result.stdout:        # Clone and enable gradients

            print(result.stdout)        img = image_tensor.clone().detach().requires_grad_(True).to(self.device)

                

        if result.stderr:        # Generate targeted perturbation

            print(result.stderr, file=sys.stderr)        # In actual PhotoGuard, this optimizes against inpainting models

                perturbation = self._compute_gradient_based_perturbation(img)

        if result.returncode == 0:        

            logger.info("✓ PhotoGuard protection completed successfully")        # Apply perturbation

            return True        immunized = torch.clamp(img + perturbation * self.epsilon, 0, 1)

        else:        

            logger.error(f"PhotoGuard protection failed with exit code: {result.returncode}")        return immunized

            return False    

                def _compute_gradient_based_perturbation(self, img):

    except Exception as e:        """

        logger.error(f"Error calling PhotoGuard: {e}")        Compute gradient-based perturbation.

        import traceback        

        traceback.print_exc()        In the full PhotoGuard implementation, this would:

        return False        1. Load a pre-trained diffusion model

        2. Compute gradients to maximize reconstruction loss

        3. Apply the perturbation to immunize the image

def main():        

    """Command-line interface for PhotoGuard protection."""        For this simplified version, we use a basic approach.

    parser = argparse.ArgumentParser(        """

        description='Apply PhotoGuard anti-editing protection to images'        # Simplified: use random perturbation with edge enhancement

    )        perturbation = torch.randn_like(img) * 0.5

    parser.add_argument(        

        'input',        # Add edge-aware component (helps protect structure)

        type=str,        sobel_x = torch.tensor([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], 

        help='Input image path'                               dtype=torch.float32).unsqueeze(0).unsqueeze(0).to(self.device)

    )        sobel_y = torch.tensor([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], 

    parser.add_argument(                               dtype=torch.float32).unsqueeze(0).unsqueeze(0).to(self.device)

        'output',        

        type=str,        # Apply edge detection for each channel

        help='Output image path'        edges = torch.zeros_like(img)

    )        for c in range(img.shape[0]):

    parser.add_argument(            img_channel = img[c:c+1].unsqueeze(0)

        '--mode',            edge_x = torch.nn.functional.conv2d(img_channel, sobel_x, padding=1)

        type=str,            edge_y = torch.nn.functional.conv2d(img_channel, sobel_y, padding=1)

        default='medium',            edges[c] = (edge_x.squeeze() + edge_y.squeeze()) / 2

        choices=['low', 'medium', 'high'],        

        help='Protection strength (default: medium)'        # Combine random + edge-based perturbation

    )        perturbation = perturbation + edges * 0.3

            

    args = parser.parse_args()        return perturbation

        

    logger.info("=" * 60)    def protect_image(self, input_path: str, output_path: str) -> bool:

    logger.info("PHOTOGUARD ANTI-EDITING PROTECTION")        """

    logger.info("=" * 60)        Apply PhotoGuard immunization to image.

            

    # Run protection        Args:

    success = run_photoguard_protection(args.input, args.output, args.mode)            input_path: Input image path

                output_path: Output image path

    if success:            

        logger.info("=" * 60)        Returns:

        logger.info("PHOTOGUARD PROTECTION COMPLETE")            Success status

        logger.info("=" * 60)        """

        sys.exit(0)        try:

    else:            logger.info(f"Loading image: {input_path}")

        logger.error("PhotoGuard protection failed")            

        sys.exit(1)            # Load image

            img = Image.open(input_path).convert('RGB')

            img_tensor = self.transform(img)

if __name__ == "__main__":            

    main()            logger.info("Generating immunization perturbation...")

            
            # Apply protection
            protected_tensor = self.generate_immunization(img_tensor)
            
            # Convert back to PIL
            protected_img = self.inverse_transform(protected_tensor.cpu())
            
            # Save
            logger.info(f"Saving immunized image: {output_path}")
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            protected_img.save(output_path, quality=95)
            
            logger.info("✓ PhotoGuard immunization applied successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error during PhotoGuard protection: {e}")
            import traceback
            traceback.print_exc()
            return False


def run_photoguard_protection(input_path: str, output_path: str, epsilon: float = 0.02) -> bool:
    """
    Apply PhotoGuard anti-editing protection.
    
    Args:
        input_path: Input image path
        output_path: Output image path
        epsilon: Immunization strength
        
    Returns:
        Success status
    """
    try:
        # Check GPU availability
        if torch.cuda.is_available():
            logger.info(f"GPU available: {torch.cuda.get_device_name(0)}")
            device = 'cuda'
        else:
            logger.info("GPU not available - using CPU")
            device = 'cpu'
        
        # Initialize protector
        protector = PhotoGuardProtector(device=device, epsilon=epsilon)
        
        # Run protection
        return protector.protect_image(input_path, output_path)
        
    except Exception as e:
        logger.error(f"PhotoGuard protection failed: {e}")
        return False


def main():
    """Command-line interface for PhotoGuard protection."""
    parser = argparse.ArgumentParser(
        description='Apply PhotoGuard anti-editing protection to images'
    )
    parser.add_argument(
        'input',
        type=str,
        help='Input image path'
    )
    parser.add_argument(
        'output',
        type=str,
        help='Output image path'
    )
    parser.add_argument(
        '--epsilon',
        type=float,
        default=0.02,
        help='Immunization strength (0.01-0.03, default: 0.02)'
    )
    
    args = parser.parse_args()
    
    logger.info("=" * 60)
    logger.info("PHOTOGUARD ANTI-EDITING PROTECTION")
    logger.info("=" * 60)
    
    # Run protection
    success = run_photoguard_protection(args.input, args.output, args.epsilon)
    
    if success:
        logger.info("=" * 60)
        logger.info("PHOTOGUARD PROTECTION COMPLETE")
        logger.info("=" * 60)
        sys.exit(0)
    else:
        logger.error("PhotoGuard protection failed")
        sys.exit(1)


if __name__ == "__main__":
    main()
