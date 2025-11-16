"""
DeepSafe FastAPI Server
Optional REST API for image protection service
"""

import sys
import os
from pathlib import Path
import shutil
from typing import Optional

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from orchestrator.pipeline_runner import DeepSafePipeline

try:
    from fastapi import FastAPI, File, UploadFile, Form, HTTPException
    from fastapi.responses import FileResponse, JSONResponse
    from fastapi.middleware.cors import CORSMiddleware
    import uvicorn
except ImportError:
    print("FastAPI not installed. Install with: pip install fastapi uvicorn python-multipart")
    sys.exit(1)


# Initialize FastAPI app
app = FastAPI(
    title="DeepSafe AI Protection API",
    description="AI-Resistant Image Protection System",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize pipeline
pipeline = DeepSafePipeline()


@app.get("/")
async def root():
    """API root endpoint."""
    return {
        "name": "DeepSafe AI Protection API",
        "version": "1.0.0",
        "status": "online",
        "endpoints": {
            "/protect": "POST - Protect an image",
            "/health": "GET - Health check",
            "/docs": "GET - API documentation"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "pipeline": "ready",
        "environments": {
            "fawkes": "available",
            "mist": "available",
            "photoguard": "available"
        }
    }


@app.post("/protect")
async def protect_image(
    file: UploadFile = File(...),
    enable_fawkes: bool = Form(True),
    enable_mist: bool = Form(True),
    enable_photoguard: bool = Form(True),
    enable_metadata: bool = Form(True),
    enable_watermark: bool = Form(True)
):
    """
    Protect an uploaded image.
    
    Args:
        file: Image file to protect
        enable_fawkes: Enable identity protection
        enable_mist: Enable adversarial protection
        enable_photoguard: Enable anti-editing protection
        enable_metadata: Enable C2PA metadata
        enable_watermark: Enable invisible watermark
        
    Returns:
        Protected image file
    """
    try:
        # Validate file type
        if not file.content_type.startswith('image/'):
            raise HTTPException(
                status_code=400,
                detail="File must be an image"
            )
        
        # Save uploaded file temporarily
        upload_dir = pipeline.temp_dir / "uploads"
        upload_dir.mkdir(exist_ok=True)
        
        input_path = upload_dir / file.filename
        
        with open(input_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Run protection pipeline
        output_path = pipeline.protect_image(
            str(input_path),
            enable_fawkes=enable_fawkes,
            enable_mist=enable_mist,
            enable_photoguard=enable_photoguard,
            enable_metadata=enable_metadata,
            enable_watermark=enable_watermark
        )
        
        if not output_path:
            raise HTTPException(
                status_code=500,
                detail="Protection pipeline failed"
            )
        
        # Return protected image
        return FileResponse(
            output_path,
            media_type="image/jpeg",
            filename=f"protected_{file.filename}"
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing image: {str(e)}"
        )


@app.post("/protect/batch")
async def protect_batch(
    files: list[UploadFile] = File(...),
    enable_fawkes: bool = Form(True),
    enable_mist: bool = Form(True),
    enable_photoguard: bool = Form(True),
    enable_metadata: bool = Form(True),
    enable_watermark: bool = Form(True)
):
    """
    Protect multiple images in batch.
    
    Args:
        files: List of image files to protect
        enable_*: Protection options
        
    Returns:
        Status of batch processing
    """
    results = []
    
    for file in files:
        try:
            # Process each file
            upload_dir = pipeline.temp_dir / "uploads"
            upload_dir.mkdir(exist_ok=True)
            
            input_path = upload_dir / file.filename
            
            with open(input_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
            
            output_path = pipeline.protect_image(
                str(input_path),
                enable_fawkes=enable_fawkes,
                enable_mist=enable_mist,
                enable_photoguard=enable_photoguard,
                enable_metadata=enable_metadata,
                enable_watermark=enable_watermark
            )
            
            results.append({
                "filename": file.filename,
                "status": "success" if output_path else "failed",
                "output": str(output_path) if output_path else None
            })
            
        except Exception as e:
            results.append({
                "filename": file.filename,
                "status": "error",
                "error": str(e)
            })
    
    return JSONResponse({
        "total": len(files),
        "successful": sum(1 for r in results if r["status"] == "success"),
        "failed": sum(1 for r in results if r["status"] != "success"),
        "results": results
    })


def main():
    """Run the FastAPI server."""
    print("""
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║                    🛡️  DEEPSAFE API SERVER 🛡️                    ║
║                                                                  ║
║          AI-Resistant Image Protection REST API v1.0            ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝

Starting server on http://localhost:8000

API Documentation: http://localhost:8000/docs
Health Check: http://localhost:8000/health

Press CTRL+C to stop
""")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )


if __name__ == "__main__":
    main()
