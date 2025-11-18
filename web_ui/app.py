"""
DeepSafe Web Interface
Upload images and get protected versions with multi-layer protection.
"""

import os
import sys
from pathlib import Path
from flask import Flask, render_template, request, send_file, jsonify, session
from flask_cors import CORS
from werkzeug.utils import secure_filename
import uuid
from datetime import datetime
import json

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from orchestrator.protection_pipeline import ProtectionPipeline

app = Flask(__name__)
app.secret_key = os.urandom(24)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Enable CORS for Next.js frontend
CORS(app, 
     supports_credentials=True, 
     origins=['http://localhost:3000', 'http://localhost:3001'],
     allow_headers=['Content-Type', 'Authorization'],
     methods=['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'])

# In-memory job storage (replace with database in production)
jobs_storage = {}

# Configuration
UPLOAD_FOLDER = project_root / "web_ui" / "uploads"
OUTPUT_FOLDER = project_root / "web_ui" / "protected"
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}

# Create folders
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    """Main page."""
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and protection."""
    try:
        # Check if file was uploaded
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Please upload PNG, JPG, or JPEG'}), 400
        
        # Get form parameters
        owner_name = request.form.get('owner_name', 'Anonymous')
        protection_levels = request.form.getlist('protection_levels[]')
        fawkes_mode = request.form.get('fawkes_mode', 'high')
        photoguard_mode = request.form.get('photoguard_mode', 'high')
        watermark_strength = float(request.form.get('watermark_strength', 15.0))
        
        # Default to all protections if none selected
        if not protection_levels:
            protection_levels = ['fawkes', 'photoguard', 'watermark']
        
        # Generate unique filenames
        job_id = str(uuid.uuid4())
        filename = secure_filename(file.filename)
        file_ext = filename.rsplit('.', 1)[1].lower()
        
        input_path = UPLOAD_FOLDER / f"{job_id}_input.{file_ext}"
        output_path = OUTPUT_FOLDER / f"{job_id}_protected.jpg"
        progress_file = OUTPUT_FOLDER / f"{job_id}_progress.json"
        
        # Save uploaded file
        file.save(str(input_path))
        
        # Store job info in global storage (instead of session)
        jobs_storage[job_id] = {
            'job_id': job_id,
            'input_path': str(input_path),
            'output_path': str(output_path),
            'original_filename': filename,
            'owner_name': owner_name,
            'protection_levels': protection_levels,
            'started_at': datetime.now().isoformat(),
            'progress_file': str(progress_file)
        }
        
        # Also save to session for backwards compatibility with old UI
        session['current_job'] = jobs_storage[job_id]
        
        return jsonify({
            'success': True,
            'job_id': job_id,
            'message': 'File uploaded successfully. Starting protection...'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/protect/<job_id>', methods=['POST'])
def protect_image(job_id):
    """Apply protection to uploaded image."""
    try:
        # Try to get job from global storage first, then session
        job_info = jobs_storage.get(job_id) or session.get('current_job')
        
        if not job_info or job_info['job_id'] != job_id:
            return jsonify({'error': 'Invalid job ID'}), 400
        
        # Get parameters from job info
        input_path = job_info['input_path']
        output_path = job_info['output_path']
        owner_name = job_info['owner_name']
        protection_levels = job_info['protection_levels']
        
        # Get protection modes from request
        fawkes_mode = request.json.get('fawkes_mode', 'high')
        photoguard_mode = request.json.get('photoguard_mode', 'high')
        watermark_strength = float(request.json.get('watermark_strength', 15.0))
        
        # Run protection pipeline (pass progress_file for live dashboard)
        progress_file = job_info.get('progress_file')
        pipeline = ProtectionPipeline()
        result = pipeline.protect_image(
            input_path=input_path,
            output_path=output_path,
            owner_name=owner_name,
            protection_levels=protection_levels,
            fawkes_mode=fawkes_mode,
            photoguard_mode=photoguard_mode,
            watermark_strength=watermark_strength,
            progress_file=progress_file
        )
        
        if result['success']:
            # Update job info in both storage locations
            job_info['completed_at'] = datetime.now().isoformat()
            job_info['processing_time'] = result['processing_time']
            job_info['applied_protections'] = result['applied_protections']
            job_info['fawkes_mode'] = fawkes_mode
            job_info['photoguard_mode'] = photoguard_mode
            job_info['watermark_strength'] = watermark_strength
            jobs_storage[job_id] = job_info
            session['current_job'] = job_info
            
            return jsonify({
                'success': True,
                'job_id': job_id,
                'processing_time': result['processing_time'],
                'applied_protections': result['applied_protections'],
                'message': 'Protection applied successfully!'
            })
        else:
            return jsonify({
                'success': False,
                'error': result.get('error', 'Unknown error')
            }), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/download/<job_id>')
def download_protected(job_id):
    """Download protected image."""
    try:
        # Try global storage first, then session
        job_info = jobs_storage.get(job_id) or session.get('current_job')
        
        if not job_info or job_info['job_id'] != job_id:
            return "Invalid job ID", 400
        
        output_path = job_info['output_path']
        
        if not os.path.exists(output_path):
            return "Protected image not found", 404
        
        # Generate download filename
        original_name = job_info['original_filename']
        base_name = original_name.rsplit('.', 1)[0]
        download_name = f"{base_name}_protected.jpg"
        
        return send_file(
            output_path,
            as_attachment=True,
            download_name=download_name,
            mimetype='image/jpeg'
        )
        
    except Exception as e:
        return str(e), 500


@app.route('/preview/<job_id>')
def preview_protected(job_id):
    """Preview protected image."""
    try:
        job_info = jobs_storage.get(job_id) or session.get('current_job')
        
        if not job_info or job_info['job_id'] != job_id:
            return "Invalid job ID", 400
        
        output_path = job_info['output_path']
        
        if not os.path.exists(output_path):
            return "Protected image not found", 404
        
        return send_file(output_path, mimetype='image/jpeg')
        
    except Exception as e:
        return str(e), 500


@app.route('/metadata/<job_id>')
def get_metadata(job_id):
    """Get protection metadata."""
    try:
        job_info = jobs_storage.get(job_id) or session.get('current_job')
        
        if not job_info or job_info['job_id'] != job_id:
            return jsonify({'error': 'Invalid job ID'}), 400
        
        # Check for metadata file
        output_path = Path(job_info['output_path'])
        metadata_path = output_path.parent / f"{output_path.stem}_metadata.json"
        
        if metadata_path.exists():
            with open(metadata_path, 'r') as f:
                metadata = json.load(f)
            return jsonify(metadata)
        else:
            return jsonify({'error': 'Metadata not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/status/<job_id>')
def job_status(job_id):
    """Get job status."""
    try:
        job_info = session.get('current_job')
        
        if not job_info or job_info['job_id'] != job_id:
            return jsonify({'error': 'Invalid job ID'}), 400
        
        return jsonify({
            'job_id': job_id,
            'status': 'completed' if 'completed_at' in job_info else 'processing',
            'started_at': job_info.get('started_at'),
            'completed_at': job_info.get('completed_at'),
            'processing_time': job_info.get('processing_time'),
            'applied_protections': job_info.get('applied_protections', [])
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/dashboard/<job_id>')
def dashboard(job_id):
    """Render the real-time protection dashboard for a job."""
    job_info = session.get('current_job')
    if not job_info or job_info.get('job_id') != job_id:
        return "Invalid job ID", 400
    return render_template('dashboard.html', job_id=job_id)


@app.route('/dashboard/status/<job_id>')
def dashboard_status(job_id):
    """Return the current progress JSON for the job (if available)."""
    # Check global storage first
    job_info = jobs_storage.get(job_id)
    
    if not job_info:
        return jsonify({
            'error': 'Job not found',
            'status': 'error',
            'message': f'No job found with ID: {job_id}'
        }), 404

    progress_file = Path(job_info.get('progress_file'))
    if progress_file.exists():
        try:
            with open(progress_file, 'r') as f:
                data = json.load(f)
            return jsonify(data)
        except Exception as e:
            return jsonify({'error': f'Failed to read progress: {e}'}), 500
    else:
        # Return initial pending state if no progress file yet
        return jsonify({
            'status': 'pending',
            'stage': 'Initializing...',
            'progress': 0,
            'applied_protections': job_info.get('protection_levels', []),
            'started_at': job_info.get('started_at')
        })


@app.route('/original/<job_id>')
def original_image(job_id):
    """Return the original uploaded image for preview on the dashboard."""
    job_info = jobs_storage.get(job_id) or session.get('current_job')
    if not job_info or job_info.get('job_id') != job_id:
        return "Invalid job ID", 400
    input_path = job_info.get('input_path')
    if not input_path or not Path(input_path).exists():
        return "Original image not found", 404
    return send_file(input_path, mimetype='image/jpeg')


@app.route('/analysis/metrics/<job_id>')
def get_analysis_metrics(job_id):
    """Get real metrics for analysis page."""
    try:
        job_info = jobs_storage.get(job_id) or session.get('current_job')
        
        if not job_info or job_info['job_id'] != job_id:
            return jsonify({'error': 'Invalid job ID'}), 400
        
        input_path = job_info['input_path']
        output_path = job_info['output_path']
        protection_levels = job_info.get('protection_levels', [])
        
        # Get parameters from job info
        fawkes_mode = job_info.get('fawkes_mode', 'high')
        photoguard_mode = job_info.get('photoguard_mode', 'high')
        watermark_strength = job_info.get('watermark_strength', 15.0)
        
        # Compute PSNR
        pipeline = ProtectionPipeline()
        psnr = pipeline._compute_psnr(input_path, output_path) if Path(output_path).exists() else None
        
        # Get file sizes
        import os
        input_size = os.path.getsize(input_path) if Path(input_path).exists() else 0
        output_size = os.path.getsize(output_path) if Path(output_path).exists() else 0
        
        # Get owner and metadata info
        owner_name = job_info.get('owner_name', 'Anonymous')
        started_at = job_info.get('started_at', '')
        completed_at = job_info.get('completed_at', '')
        
        # Check for metadata file
        metadata_path = Path(output_path).parent / f"{Path(output_path).stem}_metadata.json"
        c2pa_metadata = None
        if metadata_path.exists():
            try:
                with open(metadata_path, 'r') as f:
                    c2pa_metadata = json.load(f)
            except:
                pass
        
        return jsonify({
            'success': True,
            'metrics': {
                'fawkes': {
                    'mode': fawkes_mode,
                    'psnr': round(psnr, 2) if psnr else None,
                    'applied': 'fawkes' in protection_levels
                },
                'photoguard': {
                    'mode': photoguard_mode,
                    'psnr': round(psnr, 2) if psnr else None,
                    'applied': 'photoguard' in protection_levels
                },
                'watermark': {
                    'strength': watermark_strength,
                    'applied': 'watermark' in protection_levels,
                    'owner': owner_name
                },
                'c2pa': {
                    'applied': c2pa_metadata is not None,
                    'metadata': c2pa_metadata,
                    'owner': owner_name,
                    'created': started_at,
                    'completed': completed_at
                },
                'overall': {
                    'psnr': round(psnr, 2) if psnr else None,
                    'input_size': input_size,
                    'output_size': output_size,
                    'processing_time': job_info.get('processing_time', 0),
                    'owner_name': owner_name
                }
            }
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/analysis/heatmap/<job_id>')
def get_heatmap(job_id):
    """Generate and return a 3-panel comparison: Original | Protected | Heatmap."""
    try:
        import cv2
        import numpy as np
        import matplotlib
        matplotlib.use('Agg')  # Non-interactive backend
        import matplotlib.pyplot as plt
        from io import BytesIO
        
        job_info = jobs_storage.get(job_id) or session.get('current_job')
        
        if not job_info or job_info['job_id'] != job_id:
            return "Invalid job ID", 400
        
        input_path = job_info['input_path']
        output_path = job_info['output_path']
        
        if not Path(input_path).exists() or not Path(output_path).exists():
            return "Images not found", 404
        
        # Load images (BGR format from OpenCV)
        img1_bgr = cv2.imread(str(input_path))
        img2_bgr = cv2.imread(str(output_path))
        
        # Resize to match if needed
        if img1_bgr.shape != img2_bgr.shape:
            img2_bgr = cv2.resize(img2_bgr, (img1_bgr.shape[1], img1_bgr.shape[0]))
        
        # Convert BGR to RGB for matplotlib
        img1_rgb = cv2.cvtColor(img1_bgr, cv2.COLOR_BGR2RGB)
        img2_rgb = cv2.cvtColor(img2_bgr, cv2.COLOR_BGR2RGB)
        
        # Compute absolute difference
        diff = np.abs(img1_bgr.astype(float) - img2_bgr.astype(float))
        
        # Aggregate across color channels (L2 norm for better visualization)
        diff_magnitude = np.sqrt(np.sum(diff ** 2, axis=2))
        
        # Normalize to 0-1 range with better scaling
        if diff_magnitude.max() > 0:
            # Use percentile-based normalization to avoid outliers
            p95 = np.percentile(diff_magnitude, 95)
            diff_normalized = np.clip(diff_magnitude / p95, 0, 1)
        else:
            diff_normalized = diff_magnitude
        
        # Create 3-panel comparison
        fig, axes = plt.subplots(1, 3, figsize=(18, 6))
        
        # Original image
        axes[0].imshow(img1_rgb)
        axes[0].set_title('Original Image', fontsize=14, fontweight='bold')
        axes[0].axis('off')
        
        # Protected image
        axes[1].imshow(img2_rgb)
        axes[1].set_title('Protected Image', fontsize=14, fontweight='bold')
        axes[1].axis('off')
        
        # Heatmap with better colormap
        im = axes[2].imshow(diff_normalized, cmap='jet', interpolation='bilinear')
        axes[2].set_title('Perturbation Heatmap', fontsize=14, fontweight='bold')
        axes[2].axis('off')
        
        # Add colorbar with labels
        cbar = plt.colorbar(im, ax=axes[2], fraction=0.046, pad=0.04)
        cbar.set_label('Perturbation Intensity', rotation=270, labelpad=20)
        
        plt.tight_layout()
        
        # Save to bytes buffer
        buf = BytesIO()
        plt.savefig(buf, format='png', bbox_inches='tight', dpi=120)
        buf.seek(0)
        plt.close(fig)
        
        return send_file(buf, mimetype='image/png')
        
    except Exception as e:
        return str(e), 500


@app.route('/analysis/difference/<job_id>')
def get_difference_map(job_id):
    """Generate 3-panel comparison with enhanced difference visualization."""
    try:
        import cv2
        import numpy as np
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        from io import BytesIO
        
        job_info = jobs_storage.get(job_id) or session.get('current_job')
        
        if not job_info or job_info['job_id'] != job_id:
            return "Invalid job ID", 400
        
        input_path = job_info['input_path']
        output_path = job_info['output_path']
        
        if not Path(input_path).exists() or not Path(output_path).exists():
            return "Images not found", 404
        
        # Load images
        img1_bgr = cv2.imread(str(input_path))
        img2_bgr = cv2.imread(str(output_path))
        
        # Resize to match if needed
        if img1_bgr.shape != img2_bgr.shape:
            img2_bgr = cv2.resize(img2_bgr, (img1_bgr.shape[1], img1_bgr.shape[0]))
        
        # Convert BGR to RGB for matplotlib
        img1_rgb = cv2.cvtColor(img1_bgr, cv2.COLOR_BGR2RGB)
        img2_rgb = cv2.cvtColor(img2_bgr, cv2.COLOR_BGR2RGB)
        
        # Compute absolute difference
        diff = cv2.absdiff(img1_bgr, img2_bgr)
        diff_rgb = cv2.cvtColor(diff, cv2.COLOR_BGR2RGB)
        
        # Amplify differences for better visibility (5x instead of 10x for better quality)
        diff_amplified = np.clip(diff_rgb.astype(float) * 5, 0, 255).astype(np.uint8)
        
        # Create 3-panel comparison
        fig, axes = plt.subplots(1, 3, figsize=(18, 6))
        
        # Original image
        axes[0].imshow(img1_rgb)
        axes[0].set_title('Original Image', fontsize=14, fontweight='bold')
        axes[0].axis('off')
        
        # Protected image
        axes[1].imshow(img2_rgb)
        axes[1].set_title('Immunized Image', fontsize=14, fontweight='bold')
        axes[1].axis('off')
        
        # Difference map
        axes[2].imshow(diff_amplified)
        axes[2].set_title('Difference (5× Amplified)', fontsize=14, fontweight='bold')
        axes[2].axis('off')
        
        plt.tight_layout()
        
        # Save to bytes buffer
        buf = BytesIO()
        plt.savefig(buf, format='png', bbox_inches='tight', dpi=120)
        buf.seek(0)
        plt.close(fig)
        
        return send_file(buf, mimetype='image/png')
        
    except Exception as e:
        return str(e), 500


if __name__ == '__main__':
    print("=" * 70)
    print("DeepSafe Web Interface Starting...")
    print("=" * 70)
    print(f"Upload folder: {UPLOAD_FOLDER}")
    print(f"Output folder: {OUTPUT_FOLDER}")
    print("=" * 70)
    print("\n🌐 Starting server on http://localhost:5000")
    print("Press Ctrl+C to stop\n")
    
    # Disable reloader to prevent jobs_storage from being cleared
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
