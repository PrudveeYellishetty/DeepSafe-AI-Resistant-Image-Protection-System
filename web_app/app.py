"""
DeepSafe Flask Web Application
Image Protection Interface with Web UI
"""

import os
import sys
from pathlib import Path
from datetime import datetime
import uuid
from werkzeug.utils import secure_filename
from werkzeug.exceptions import RequestEntityTooLarge
import logging

from flask import Flask, render_template, request, jsonify, send_file, redirect, url_for
from flask_cors import CORS

# Add parent directory to path to import lightweight_protection
sys.path.insert(0, str(Path(__file__).parent.parent))

from lightweight_protection.pipeline import LightweightPipeline
from lightweight_protection.image_verifier import ImageVerifier

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[%(name)s] %(levelname)s: %(message)s'
)
logger = logging.getLogger(__name__)

# Flask app configuration
app = Flask(__name__)
CORS(app)

# Upload configuration
UPLOAD_FOLDER = Path(__file__).parent / 'uploads'
PROTECTED_FOLDER = Path(__file__).parent / 'protected_images'
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'bmp', 'gif', 'tiff'}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB

app.config['UPLOAD_FOLDER'] = str(UPLOAD_FOLDER)
app.config['PROTECTED_FOLDER'] = str(PROTECTED_FOLDER)
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Ensure folders exist
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)
PROTECTED_FOLDER.mkdir(parents=True, exist_ok=True)

# Initialize protection pipeline
try:
    pipeline = LightweightPipeline(
        face_strength=0.04,
        edit_strength=0.025,
        watermark_strength=12.0
    )
    logger.info("✓ Protection pipeline initialized successfully")
except Exception as e:
    logger.error(f"✗ Failed to initialize pipeline: {e}")
    pipeline = None

# Initialize image verifier
try:
    verifier = ImageVerifier()
    logger.info("✓ Image verifier initialized successfully")
except Exception as e:
    logger.error(f"✗ Failed to initialize verifier: {e}")
    verifier = None


def allowed_file(filename):
    """Check if file has allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def get_unique_filename(filename):
    """Generate unique filename with UUID."""
    ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else 'jpg'
    return f"{uuid.uuid4()}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{ext}"


@app.route('/')
def index():
    """Render home page."""
    return render_template('index.html')


@app.route('/api/protect', methods=['POST'])
def protect_image():
    """
    API endpoint to protect image.
    
    Expected form data:
    - image: uploaded image file
    - owner_name: owner name for watermark
    - face_protection: bool (default: true)
    - edit_protection: bool (default: true)
    - watermark: bool (default: true)
    - watermark_text: custom watermark text (optional)
    """
    
    try:
        # Check if pipeline is initialized
        if pipeline is None:
            return jsonify({
                'success': False,
                'error': 'Protection pipeline not initialized'
            }), 500
        
        # Validate request
        if 'image' not in request.files:
            return jsonify({
                'success': False,
                'error': 'No image file provided'
            }), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({
                'success': False,
                'error': 'No file selected'
            }), 400
        
        if not allowed_file(file.filename):
            return jsonify({
                'success': False,
                'error': f'File type not allowed. Allowed types: {", ".join(ALLOWED_EXTENSIONS)}'
            }), 400
        
        # Get protection parameters
        owner_name = request.form.get('owner_name', 'DeepSafe User')
        face_protection = request.form.get('face_protection', 'true').lower() == 'true'
        edit_protection = request.form.get('edit_protection', 'true').lower() == 'true'
        watermark = request.form.get('watermark', 'true').lower() == 'true'
        watermark_text = request.form.get('watermark_text', '')
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        unique_filename = get_unique_filename(filename)
        input_path = UPLOAD_FOLDER / unique_filename
        file.save(str(input_path))
        
        logger.info(f"✓ File uploaded: {unique_filename}")
        
        # Prepare protection layers
        protection_layers = []
        if face_protection:
            protection_layers.append("face")
        if edit_protection:
            protection_layers.append("edit")
        if watermark:
            protection_layers.append("watermark")
        
        if not protection_layers:
            return jsonify({
                'success': False,
                'error': 'At least one protection layer must be enabled'
            }), 400
        
        # Generate output filename
        output_filename = f"protected_{unique_filename}"
        output_path = PROTECTED_FOLDER / output_filename
        
        # Apply protection
        logger.info(f"Starting protection for {unique_filename}...")
        result = pipeline.protect_image(
            input_path=str(input_path),
            output_path=str(output_path),
            owner_name=owner_name,
            protection_layers=protection_layers,
            watermark_text=watermark_text if watermark_text else None
        )
        
        if result['success']:
            logger.info(f"✓ Protection successful: {output_filename}")
            
            # Clean up uploaded file
            try:
                input_path.unlink()
            except:
                pass
            
            return jsonify({
                'success': True,
                'message': 'Image protected successfully',
                'download_url': url_for('download_protected', filename=output_filename),
                'metadata': result.get('metadata', {}),
                'protection_time': result.get('total_time', 0)
            }), 200
        else:
            logger.error(f"✗ Protection failed: {result.get('error')}")
            
            # Clean up files
            try:
                input_path.unlink()
            except:
                pass
            if output_path.exists():
                output_path.unlink()
            
            return jsonify({
                'success': False,
                'error': result.get('error', 'Protection failed')
            }), 500
    
    except RequestEntityTooLarge:
        return jsonify({
            'success': False,
            'error': f'File too large. Maximum size: 50MB'
        }), 413
    
    except Exception as e:
        logger.error(f"✗ Unexpected error: {e}", exc_info=True)
        return jsonify({
            'success': False,
            'error': f'Unexpected error: {str(e)}'
        }), 500


@app.route('/download/<filename>')
def download_protected(filename):
    """Download protected image."""
    try:
        filename = secure_filename(filename)
        filepath = PROTECTED_FOLDER / filename
        
        if not filepath.exists():
            return jsonify({
                'success': False,
                'error': 'File not found'
            }), 404
        
        return send_file(
            str(filepath),
            as_attachment=True,
            download_name=filename
        )
    
    except Exception as e:
        logger.error(f"✗ Download error: {e}")
        return jsonify({
            'success': False,
            'error': 'Download failed'
        }), 500


@app.route('/api/status')
def status():
    """Check API status and pipeline readiness."""
    return jsonify({
        'status': 'online',
        'pipeline_ready': pipeline is not None,
        'verifier_ready': verifier is not None,
        'max_file_size': '50MB',
        'supported_formats': list(ALLOWED_EXTENSIONS),
        'processing_time': '4-8 seconds (CPU)'
    })


@app.route('/api/verify', methods=['POST'])
def verify_image():
    """
    API endpoint to verify image protection.
    
    Expected form data:
    - image: uploaded image file
    """
    
    try:
        # Check if verifier is initialized
        if verifier is None:
            return jsonify({
                'success': False,
                'error': 'Image verifier not initialized'
            }), 500
        
        # Validate request
        if 'image' not in request.files:
            return jsonify({
                'success': False,
                'error': 'No image file provided'
            }), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({
                'success': False,
                'error': 'No file selected'
            }), 400
        
        if not allowed_file(file.filename):
            return jsonify({
                'success': False,
                'error': f'File type not allowed. Allowed types: {", ".join(ALLOWED_EXTENSIONS)}'
            }), 400
        
        # Save uploaded file temporarily
        filename = secure_filename(file.filename)
        unique_filename = get_unique_filename(filename)
        input_path = UPLOAD_FOLDER / unique_filename
        file.save(str(input_path))
        
        logger.info(f"✓ File uploaded for verification: {unique_filename}")
        
        # Perform verification
        logger.info(f"Starting verification for {unique_filename}...")
        verification_results = verifier.verify_image(str(input_path))
        
        # Clean up uploaded file
        try:
            input_path.unlink()
        except:
            pass
        
        if verification_results['success']:
            logger.info(f"✓ Verification complete: Protected={verification_results['is_protected']}")
            
            return jsonify({
                'success': True,
                'is_protected': verification_results['is_protected'],
                'confidence_score': verification_results['confidence_score'],
                'file_info': verification_results['file_info'],
                'watermark_detection': verification_results['watermark_detection'],
                'protection_indicators': verification_results['protection_indicators'],
                'quality_metrics': verification_results['quality_metrics'],
                'manipulation_indicators': verification_results['manipulation_indicators']
            }), 200
        else:
            logger.error(f"✗ Verification failed: {verification_results.get('error')}")
            return jsonify({
                'success': False,
                'error': verification_results.get('error', 'Verification failed')
            }), 500
    
    except RequestEntityTooLarge:
        return jsonify({
            'success': False,
            'error': f'File too large. Maximum size: 50MB'
        }), 413
    
    except Exception as e:
        logger.error(f"✗ Unexpected error in verification: {e}", exc_info=True)
        return jsonify({
            'success': False,
            'error': f'Unexpected error: {str(e)}'
        }), 500


@app.errorhandler(413)
def too_large(e):
    """Handle file too large error."""
    return jsonify({
        'success': False,
        'error': 'File too large. Maximum size: 50MB'
    }), 413


@app.errorhandler(404)
def not_found(e):
    """Handle not found error."""
    return jsonify({
        'success': False,
        'error': 'Resource not found'
    }), 404


@app.errorhandler(500)
def server_error(e):
    """Handle server error."""
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500


if __name__ == '__main__':
    logger.info("=" * 70)
    logger.info("DeepSafe Flask Web Application")
    logger.info("=" * 70)
    logger.info(f"Upload folder: {UPLOAD_FOLDER}")
    logger.info(f"Protected folder: {PROTECTED_FOLDER}")
    logger.info(f"Max file size: {MAX_FILE_SIZE / (1024*1024):.0f}MB")
    logger.info("=" * 70)
    logger.info("Starting Flask server...")
    logger.info("Access at: http://localhost:5000")
    logger.info("=" * 70)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
