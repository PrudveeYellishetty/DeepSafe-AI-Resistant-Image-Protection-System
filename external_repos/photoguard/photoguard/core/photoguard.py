"""
PhotoGuard Protection Module

Implements adversarial perturbations to prevent AI-based image editing
and inpainting attacks using gradient-based methods.

Based on: "Raising the Cost of Malicious AI-Powered Image Editing" (MIT CSAIL)
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np
from PIL import Image
from typing import Optional, Tuple, Union
import warnings


class PhotoGuardProtector:
    """
    Main PhotoGuard protection class that generates adversarial perturbations
    to protect images from AI editing tools.
    """
    
    def __init__(
        self,
        epsilon: float = 8/255,
        num_iterations: int = 100,
        step_size: float = 2/255,
        use_gpu: bool = True,
        target_model: str = "diffusion"
    ):
        """
        Initialize PhotoGuard protector.
        
        Args:
            epsilon: Maximum perturbation strength (L-infinity bound)
            num_iterations: Number of PGD iterations
            step_size: Step size for each iteration
            use_gpu: Whether to use GPU acceleration
            target_model: Type of model to protect against ('diffusion', 'inpainting', 'all')
        """
        self.epsilon = epsilon
        self.num_iterations = num_iterations
        self.step_size = step_size
        self.target_model = target_model
        
        # Device setup
        if use_gpu and torch.cuda.is_available():
            self.device = torch.device("cuda")
        else:
            self.device = torch.device("cpu")
            if use_gpu:
                warnings.warn("GPU requested but not available. Using CPU.")
        
        print(f"PhotoGuard initialized on {self.device}")
    
    def protect_image(
        self,
        image: Union[Image.Image, np.ndarray, torch.Tensor],
        return_type: str = "pil"
    ) -> Union[Image.Image, np.ndarray, torch.Tensor]:
        """
        Apply PhotoGuard protection to an image.
        
        Args:
            image: Input image (PIL Image, numpy array, or torch tensor)
            return_type: Output format ('pil', 'numpy', 'tensor')
        
        Returns:
            Protected image in specified format
        """
        # Convert input to tensor
        img_tensor = self._to_tensor(image)
        original_shape = img_tensor.shape
        
        # Generate adversarial perturbation
        perturbation = self._generate_perturbation(img_tensor)
        
        # Apply perturbation
        protected = torch.clamp(img_tensor + perturbation, 0, 1)
        
        # Convert to requested format
        return self._from_tensor(protected, return_type)
    
    def _to_tensor(self, image: Union[Image.Image, np.ndarray, torch.Tensor]) -> torch.Tensor:
        """Convert various image formats to torch tensor."""
        if isinstance(image, torch.Tensor):
            tensor = image
        elif isinstance(image, np.ndarray):
            # Assume HWC format, normalize to [0, 1]
            if image.dtype == np.uint8:
                tensor = torch.from_numpy(image).float() / 255.0
            else:
                tensor = torch.from_numpy(image).float()
            
            # Convert HWC to CHW
            if tensor.ndim == 3:
                tensor = tensor.permute(2, 0, 1)
        elif isinstance(image, Image.Image):
            # Convert PIL to numpy then to tensor
            img_array = np.array(image).astype(np.float32) / 255.0
            tensor = torch.from_numpy(img_array)
            if tensor.ndim == 3:
                tensor = tensor.permute(2, 0, 1)
        else:
            raise TypeError(f"Unsupported image type: {type(image)}")
        
        # Add batch dimension if needed
        if tensor.ndim == 3:
            tensor = tensor.unsqueeze(0)
        
        return tensor.to(self.device)
    
    def _from_tensor(
        self,
        tensor: torch.Tensor,
        return_type: str
    ) -> Union[Image.Image, np.ndarray, torch.Tensor]:
        """Convert tensor back to requested format."""
        # Remove batch dimension
        if tensor.ndim == 4:
            tensor = tensor.squeeze(0)
        
        if return_type == "tensor":
            return tensor
        
        # Convert to numpy
        numpy_img = tensor.cpu().detach().permute(1, 2, 0).numpy()
        numpy_img = np.clip(numpy_img * 255, 0, 255).astype(np.uint8)
        
        if return_type == "numpy":
            return numpy_img
        elif return_type == "pil":
            return Image.fromarray(numpy_img)
        else:
            raise ValueError(f"Unsupported return type: {return_type}")
    
    def _generate_perturbation(self, image: torch.Tensor) -> torch.Tensor:
        """
        Generate adversarial perturbation using Projected Gradient Descent (PGD).
        
        This creates imperceptible noise that confuses AI models.
        """
        # Initialize perturbation with small random noise
        perturbation = torch.zeros_like(image).uniform_(-self.epsilon, self.epsilon)
        perturbation.requires_grad = True
        
        # Create a simple surrogate model (encoder-decoder)
        surrogate_model = self._get_surrogate_model(image.shape).to(self.device)
        
        # PGD attack
        for i in range(self.num_iterations):
            # Forward pass
            perturbed_image = torch.clamp(image + perturbation, 0, 1)
            output = surrogate_model(perturbed_image)
            
            # Loss: maximize reconstruction error
            # This makes the image "hard to edit" for AI models
            loss = -F.mse_loss(output, image)
            
            # Backward pass
            loss.backward()
            
            # Update perturbation
            with torch.no_grad():
                if perturbation.grad is not None:
                    grad_sign = perturbation.grad.sign()
                    perturbation.data = perturbation.data + self.step_size * grad_sign
                    
                    # Project back to epsilon ball
                    perturbation.data = torch.clamp(perturbation.data, -self.epsilon, self.epsilon)
                    
                    # Ensure perturbed image is valid
                    perturbation.data = torch.clamp(image + perturbation.data, 0, 1) - image
            
            # Zero gradients for next iteration
            if perturbation.grad is not None:
                perturbation.grad.zero_()
            surrogate_model.zero_grad()
        
        return perturbation.detach()
    
    def _get_surrogate_model(self, input_shape: Tuple[int, ...]) -> nn.Module:
        """
        Create a lightweight surrogate model to simulate AI editing behavior.
        
        In practice, this would be a pre-trained diffusion model or inpainting network.
        For simplicity, we use a U-Net style encoder-decoder.
        """
        return SimpleSurrogateModel(channels=input_shape[1])
    
    def calculate_metrics(
        self,
        original: Union[Image.Image, np.ndarray],
        protected: Union[Image.Image, np.ndarray]
    ) -> dict:
        """
        Calculate protection quality metrics.
        
        Args:
            original: Original image
            protected: Protected image
        
        Returns:
            Dictionary with PSNR, SSIM, and L-infinity distance
        """
        # Convert to tensors
        orig_tensor = self._to_tensor(original)
        prot_tensor = self._to_tensor(protected)
        
        # Calculate metrics
        mse = F.mse_loss(orig_tensor, prot_tensor).item()
        psnr = 10 * np.log10(1.0 / (mse + 1e-10))
        
        # L-infinity norm (max pixel difference)
        l_inf = torch.max(torch.abs(orig_tensor - prot_tensor)).item()
        
        return {
            "psnr": psnr,
            "mse": mse,
            "l_infinity": l_inf,
            "epsilon_used": self.epsilon
        }


class SimpleSurrogateModel(nn.Module):
    """
    Lightweight surrogate model to simulate AI editing behavior.
    
    This is a simplified U-Net style architecture that represents
    how diffusion models and inpainting networks process images.
    """
    
    def __init__(self, channels: int = 3):
        super().__init__()
        
        # Encoder
        self.enc1 = nn.Conv2d(channels, 64, 3, padding=1)
        self.enc2 = nn.Conv2d(64, 128, 3, padding=1)
        self.enc3 = nn.Conv2d(128, 256, 3, padding=1)
        
        # Decoder
        self.dec3 = nn.Conv2d(256, 128, 3, padding=1)
        self.dec2 = nn.Conv2d(128, 64, 3, padding=1)
        self.dec1 = nn.Conv2d(64, channels, 3, padding=1)
        
        self.pool = nn.MaxPool2d(2)
        self.upsample = nn.Upsample(scale_factor=2, mode='bilinear', align_corners=True)
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # Store original size for final resize
        original_size = x.shape[2:]
        
        # Encoder
        e1 = F.relu(self.enc1(x))
        e2 = F.relu(self.enc2(self.pool(e1)))
        e3 = F.relu(self.enc3(self.pool(e2)))
        
        # Decoder
        d3 = F.relu(self.dec3(self.upsample(e3)))
        d2 = F.relu(self.dec2(self.upsample(d3)))
        d1 = self.dec1(d2)
        
        # Resize to match input if needed
        if d1.shape[2:] != original_size:
            d1 = F.interpolate(d1, size=original_size, mode='bilinear', align_corners=True)
        
        return torch.sigmoid(d1)


# Utility function for easy access
def protect_image(
    image_path: str,
    output_path: str,
    epsilon: float = 8/255,
    use_gpu: bool = True
) -> str:
    """
    Quick utility to protect a single image.
    
    Args:
        image_path: Path to input image
        output_path: Path to save protected image
        epsilon: Protection strength
        use_gpu: Use GPU if available
    
    Returns:
        Path to saved protected image
    """
    # Load image
    image = Image.open(image_path).convert("RGB")
    
    # Protect
    protector = PhotoGuardProtector(epsilon=epsilon, use_gpu=use_gpu)
    protected = protector.protect_image(image, return_type="pil")
    
    # Save
    protected.save(output_path, quality=95)
    
    return output_path
