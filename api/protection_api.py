"""
DeepSafe Protection API
FastAPI service for image protection with multi-layer options.

Endpoints:
- POST /api/protect - Protect an image
- POST /api/verify - Verify ownership of an image
- GET /api/status - Check service status
"""

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
import sys
import uuid
import shutil
from pathlib import Path
from datetime import datetime

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from orchestrator.protection_pipeline import ProtectionPipeline
from ownership_proof import OwnershipProofSystem

# Initialize FastAPI
app = FastAPI(
    title="DeepSafe Protection API",
    description="Multi-layer image protection service with Fawkes, PhotoGuard, and Watermarking",
    version="1.0.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
pipeline = ProtectionPipeline()
ownership_system = OwnershipProofSystem("ownership_database.json")

# Directories
UPLOAD_DIR = project_root / "temp" / "uploads"
OUTPUT_DIR = project_root / "output" / "api"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# Models
class ProtectionRequest(BaseModel):
    """Protection request configuration."""
    owner_name: str
    protection_levels: List[str] = ["watermark"]  # fawkes, photoguard, watermark
    fawkes_mode: str = "high"  # low, mid, high
    photoguard_mode: str = "high"  # low, high
    watermark_text: Optional[str] = None
    watermark_strength: float = 15.0
    register_ownership: bool = True  # Auto-register in database


class VerifyRequest(BaseModel):
    """Verification request."""
    pass


# Endpoints
@app.get("/")
async def root():
    """API root."""
    return {
        "service": "DeepSafe Protection API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "protect": "/api/protect",
            "verify": "/api/verify",
            "status": "/api/status"
        }
    }


@app.get("/api/status")
async def status():
    """Service status check."""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "available_protections": ["fawkes", "photoguard", "watermark"],
        "gpu_available": True  # TODO: Detect GPU
    }


@app.post("/api/protect")
async def protect_image(
    file: UploadFile = File(...),
    owner_name: str = Form(...),
    protection_levels: str = Form("watermark"),  # Comma-separated
    fawkes_mode: str = Form("high"),
    photoguard_mode: str = Form("high"),
    watermark_text: Optional[str] = Form(None),
    watermark_strength: float = Form(15.0),
    register_ownership: bool = Form(True)
):
    """
    Protect an uploaded image.
    
    Args:
        file: Image file to protect
        owner_name: Owner name
        protection_levels: Comma-separated protections (e.g., "fawkes,photoguard,watermark")
        fawkes_mode: Fawkes protection level (low/mid/high)
        photoguard_mode: PhotoGuard protection level (low/high)
        watermark_text: Custom watermark text (optional)
        watermark_strength: Watermark strength 5-20
        register_ownership: Auto-register for ownership verification
    
    Returns:
        Protected image file and metadata
    """
    try:
        # Generate unique ID for this request
        request_id = str(uuid.uuid4())[:8]
        
        # Save uploaded file
        file_ext = Path(file.filename).suffix
        input_path = UPLOAD_DIR / f"{request_id}_input{file_ext}"
        
        with open(input_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Parse protection levels
        levels = [p.strip() for p in protection_levels.split(",")]
        
        # Output path
        output_filename = f"{Path(file.filename).stem}_protected{file_ext}"
        output_path = OUTPUT_DIR / f"{request_id}_{output_filename}"
        
        # Run protection pipeline
        result = pipeline.protect_image(
            input_path=str(input_path),
            output_path=str(output_path),
            owner_name=owner_name,
            protection_levels=levels,
            fawkes_mode=fawkes_mode,
            photoguard_mode=photoguard_mode,
            watermark_text=watermark_text,
            watermark_strength=watermark_strength
        )
        
        if not result['success']:
            raise HTTPException(status_code=500, detail=result.get('error', 'Protection failed'))
        
        # Register ownership if requested and watermark was applied
        registration_id = None
        if register_ownership and "watermark" in result['applied_protections']:
            try:
                registration_id = ownership_system.register_watermarked_image(
                    original_path=str(input_path),
                    watermarked_path=str(output_path),
                    owner_name=owner_name,
                    metadata={
                        'request_id': request_id,
                        'original_filename': file.filename,
                        'protection_levels': levels,
                        'api_protected': True
                    }
                )
            except Exception as e:
                # Non-fatal error
                print(f"Ownership registration failed: {e}")
        
        # Return protected image
        return FileResponse(
            path=str(output_path),
            filename=output_filename,
            media_type=f"image/{file_ext[1:]}",
            headers={
                "X-Request-ID": request_id,
                "X-Applied-Protections": ",".join(result['applied_protections']),
                "X-Processing-Time": str(result['processing_time']),
                "X-Registration-ID": registration_id or "none"
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        # Cleanup uploaded file
        if input_path.exists():
            input_path.unlink()


@app.post("/api/verify")
async def verify_ownership(
    file: UploadFile = File(...)
):
    """
    Verify ownership of an uploaded image.
    
    Args:
        file: Image file to verify
    
    Returns:
        Verification result with ownership information
    """
    try:
        # Generate unique ID
        request_id = str(uuid.uuid4())[:8]
        
        # Save uploaded file
        file_ext = Path(file.filename).suffix
        verify_path = UPLOAD_DIR / f"{request_id}_verify{file_ext}"
        
        with open(verify_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Verify ownership
        result = ownership_system.verify_ownership(str(verify_path))
        
        # Cleanup
        verify_path.unlink()
        
        return JSONResponse(content={
            "verified": result.get('verified', False),
            "owner": result.get('owner'),
            "registration_id": result.get('registration_id'),
            "confidence": result.get('confidence'),
            "match_type": result.get('match_type'),
            "registered_at": result.get('registered_at'),
            "has_watermark_signal": result.get('has_watermark_signal', False)
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/protect-json")
async def protect_image_json(
    file: UploadFile = File(...),
    owner_name: str = Form(...),
    protection_levels: str = Form("watermark"),
    fawkes_mode: str = Form("high"),
    photoguard_mode: str = Form("high"),
    watermark_text: Optional[str] = Form(None),
    watermark_strength: float = Form(15.0),
    register_ownership: bool = Form(True)
):
    """
    Protect image and return JSON with download link (for frontend).
    
    Same as /api/protect but returns JSON instead of file directly.
    """
    try:
        # Generate unique ID
        request_id = str(uuid.uuid4())[:8]
        
        # Save uploaded file
        file_ext = Path(file.filename).suffix
        input_path = UPLOAD_DIR / f"{request_id}_input{file_ext}"
        
        with open(input_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Parse protection levels
        levels = [p.strip() for p in protection_levels.split(",")]
        
        # Output path
        output_filename = f"{Path(file.filename).stem}_protected{file_ext}"
        output_path = OUTPUT_DIR / f"{request_id}_{output_filename}"
        
        # Run protection pipeline
        result = pipeline.protect_image(
            input_path=str(input_path),
            output_path=str(output_path),
            owner_name=owner_name,
            protection_levels=levels,
            fawkes_mode=fawkes_mode,
            photoguard_mode=photoguard_mode,
            watermark_text=watermark_text,
            watermark_strength=watermark_strength
        )
        
        if not result['success']:
            raise HTTPException(status_code=500, detail=result.get('error', 'Protection failed'))
        
        # Register ownership
        registration_id = None
        if register_ownership and "watermark" in result['applied_protections']:
            try:
                registration_id = ownership_system.register_watermarked_image(
                    original_path=str(input_path),
                    watermarked_path=str(output_path),
                    owner_name=owner_name,
                    metadata={
                        'request_id': request_id,
                        'original_filename': file.filename,
                        'protection_levels': levels,
                        'api_protected': True
                    }
                )
            except Exception as e:
                print(f"Ownership registration failed: {e}")
        
        # Cleanup uploaded file
        input_path.unlink()
        
        # Return JSON with download info
        return JSONResponse(content={
            "success": True,
            "request_id": request_id,
            "download_url": f"/api/download/{request_id}_{output_filename}",
            "filename": output_filename,
            "applied_protections": result['applied_protections'],
            "processing_time": result['processing_time'],
            "registration_id": registration_id,
            "metadata": result['metadata']
        })
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/download/{filename}")
async def download_protected_image(filename: str):
    """
    Download a protected image.
    
    Args:
        filename: Protected image filename
    
    Returns:
        Protected image file
    """
    file_path = OUTPUT_DIR / filename
    
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(
        path=str(file_path),
        filename=filename,
        media_type="image/*"
    )


if __name__ == "__main__":
    import uvicorn
    
    print("=" * 80)
    print("🛡️  DeepSafe Protection API Starting...")
    print("=" * 80)
    print("\nAPI Documentation: http://localhost:8000/docs")
    print("API Root: http://localhost:8000")
    print("\nEndpoints:")
    print("  - POST /api/protect - Protect an image")
    print("  - POST /api/verify - Verify ownership")
    print("  - POST /api/protect-json - Protect and get JSON response")
    print("  - GET /api/download/{filename} - Download protected image")
    print("  - GET /api/status - Service status")
    print("=" * 80)
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
