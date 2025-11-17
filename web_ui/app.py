"""
DeepSafe Web Interface
Upload images and get protected versions with multi-layer protection.
"""

import os
import sys
from pathlib import Path
from flask import Flask, render_template, request, send_file, jsonify, session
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
        
        # Store job info in session
        session['current_job'] = {
            'job_id': job_id,
            'input_path': str(input_path),
            'output_path': str(output_path),
            'original_filename': filename,
            'owner_name': owner_name,
            'protection_levels': protection_levels,
            'started_at': datetime.now().isoformat()
        }
        # Save progress filepath for dashboard updates
        session['current_job']['progress_file'] = str(progress_file)
        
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
        job_info = session.get('current_job')
        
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
            # Update job info
            job_info['completed_at'] = datetime.now().isoformat()
            job_info['processing_time'] = result['processing_time']
            job_info['applied_protections'] = result['applied_protections']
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
        job_info = session.get('current_job')
        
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
        job_info = session.get('current_job')
        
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
        job_info = session.get('current_job')
        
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
    job_info = session.get('current_job')
    if not job_info or job_info.get('job_id') != job_id:
        return jsonify({'error': 'Invalid job ID'}), 400

    progress_file = Path(job_info.get('progress_file'))
    if progress_file.exists():
        try:
            with open(progress_file, 'r') as f:
                data = json.load(f)
            return jsonify(data)
        except Exception as e:
            return jsonify({'error': f'Failed to read progress: {e}'}), 500
    else:
        return jsonify({'status': 'pending', 'progress': 0})


@app.route('/original/<job_id>')
def original_image(job_id):
    """Return the original uploaded image for preview on the dashboard."""
    job_info = session.get('current_job')
    if not job_info or job_info.get('job_id') != job_id:
        return "Invalid job ID", 400
    input_path = job_info.get('input_path')
    if not input_path or not Path(input_path).exists():
        return "Original image not found", 404
    return send_file(input_path, mimetype='image/jpeg')


if __name__ == '__main__':
    print("=" * 70)
    print("DeepSafe Web Interface Starting...")
    print("=" * 70)
    print(f"Upload folder: {UPLOAD_FOLDER}")
    print(f"Output folder: {OUTPUT_FOLDER}")
    print("=" * 70)
    print("\n🌐 Starting server on http://localhost:5000")
    print("Press Ctrl+C to stop\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
