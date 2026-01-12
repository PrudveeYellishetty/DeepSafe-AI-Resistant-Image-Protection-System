# DeepSafe Web Application

A modern, user-friendly Flask web interface for the DeepSafe image protection system.

## Features

- 🖼️ **Drag & Drop Upload** - Easy image upload with preview
- ⚙️ **Customizable Protection** - Choose which protection layers to apply
- ⚡ **Fast Processing** - 4-8 seconds per image on CPU
- 📊 **Live Progress** - Real-time progress updates
- 🎯 **Multiple Formats** - JPG, PNG, BMP, GIF, TIFF support
- 📥 **Direct Download** - Get protected images immediately
- 🔒 **Privacy First** - Images deleted after processing

## Quick Start

### 1. Setup

```bash
# From the web_app directory
chmod +x setup_webapp.sh
./setup_webapp.sh
```

### 2. Run the Application

```bash
# Activate virtual environment
source ../venv_lightweight/bin/activate

# Start Flask server
python app.py
```

The web interface will be available at `http://localhost:5000`

## File Structure

```
web_app/
├── app.py                 # Flask application
├── requirements.txt       # Flask dependencies
├── setup_webapp.sh        # Setup script
├── README.md             # This file
├── templates/
│   └── index.html        # Main page HTML
├── static/
│   ├── css/
│   │   └── style.css     # Styling
│   ├── js/
│   │   └── app.js        # JavaScript interactions
├── uploads/              # Temporary upload directory
└── protected_images/     # Protected images (for download)
```

## API Endpoints

### GET `/`
Main web interface

### GET `/api/status`
Check API status and pipeline readiness

```json
{
    "status": "online",
    "pipeline_ready": true,
    "max_file_size": "50MB",
    "supported_formats": ["jpg", "jpeg", "png", "bmp", "gif", "tiff"],
    "processing_time": "4-8 seconds (CPU)"
}
```

### POST `/api/protect`
Protect an image

**Form Data:**
- `image` (file, required) - Image file to protect
- `owner_name` (string, optional) - Owner name for watermark
- `face_protection` (boolean, default: true) - Enable anti-deepfake
- `edit_protection` (boolean, default: true) - Enable anti-editing
- `watermark` (boolean, default: true) - Enable watermarking
- `watermark_text` (string, optional) - Custom watermark text

**Response:**
```json
{
    "success": true,
    "message": "Image protected successfully",
    "download_url": "/download/protected_image.jpg",
    "metadata": {
        "face_protection": {
            "faces_detected": 1
        },
        "edit_protection": {},
        "watermark_protection": {}
    },
    "protection_time": 5.23
}
```

### GET `/download/<filename>`
Download a protected image

## Configuration

The application runs with these defaults:

- **Host:** 0.0.0.0 (all interfaces)
- **Port:** 5000
- **Debug Mode:** Enabled (disable in production)
- **Max Upload Size:** 50MB
- **Allowed Formats:** JPG, JPEG, PNG, BMP, GIF, TIFF

To change these settings, edit `app.py`:

```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

## Deployment

### Development (Current)

```bash
python app.py
```

### Production

For production deployment:

1. Set debug to False
2. Use a WSGI server (Gunicorn, uWSGI)
3. Set up reverse proxy (Nginx)
4. Enable HTTPS

Example with Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Performance

- **Single Image:** 4-8 seconds (CPU)
- **File Upload:** <1 second (depends on network)
- **File Download:** <1 second
- **Total Time:** 5-10 seconds per image

## Security Considerations

- ✓ File size limits enforced (50MB)
- ✓ File type validation
- ✓ Secure filename handling
- ✓ CORS enabled for API
- ✓ Images deleted after download
- ⚠️ HTTPS recommended for production
- ⚠️ Consider rate limiting for production
- ⚠️ Add authentication if needed

## Troubleshooting

### Port Already in Use

```bash
# Find process using port 5000
lsof -i :5000

# Kill the process
kill -9 <PID>
```

### Pipeline Not Initializing

Ensure the lightweight_protection module is properly set up:

```bash
cd ..
./setup_lightweight.sh
```

### Memory Issues

For large images or batch processing, increase available memory or process images sequentially.

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers supported

## Development

To modify the interface:

1. Edit HTML in `templates/index.html`
2. Edit CSS in `static/css/style.css`
3. Edit JavaScript in `static/js/app.js`
4. Changes are live-reloaded in debug mode

## License

Same as parent project (see LICENSE file in parent directory)

## Support

For issues or feature requests, refer to the main DeepSafe project documentation.
