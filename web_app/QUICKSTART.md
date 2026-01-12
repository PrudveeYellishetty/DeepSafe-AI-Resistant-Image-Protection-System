# 🚀 DeepSafe Web Application - Quick Start Guide

## What You've Got

A complete Flask web interface for DeepSafe with:
- 🎨 Modern, responsive UI
- 📸 Drag-and-drop image upload
- ⚙️ Customizable protection options
- 📊 Live progress tracking
- 🎯 Direct download of protected images

## Getting Started (3 Steps)

### Step 1: Install Flask Dependencies

```bash
cd web_app
chmod +x setup_webapp.sh
./setup_webapp.sh
```

This installs Flask and required packages using your existing virtual environment.

### Step 2: Start the Server

```bash
./run.sh
```

Or manually:

```bash
source ../venv_lightweight/bin/activate
python app.py
```

### Step 3: Open in Browser

Visit: **http://localhost:5000**

That's it! 🎉

## Usage

1. **Upload** - Drag an image or click to browse
2. **Configure** - Choose protection options
3. **Protect** - Click the protect button
4. **Download** - Get your protected image

## Protection Layers Explained

### 🎭 Anti-Deepfake
Prevents deepfake generation by modifying facial features in subtle ways that don't visibly degrade the image but prevent AI models from using it for face swapping or generation.

**Detects:** DeepFaceLab, FaceSwap, Face2Face, etc.

### ✏️ Anti-Editing
Adds invisible modifications that make AI-based image editing difficult or ineffective.

**Prevents:** Stable Diffusion inpainting, DALL-E editing, etc.

### 🔖 Watermark
Embeds an invisible ownership watermark that proves you're the original creator.

**Features:** Robust, imperceptible, survives compression

## Supported Formats

- JPG / JPEG
- PNG
- BMP
- GIF
- TIFF

Maximum file size: **50MB**

## File Organization

```
web_app/
├── app.py                 # Flask backend
├── templates/
│   └── index.html        # Web interface
├── static/
│   ├── css/style.css     # Styling
│   └── js/app.js         # Frontend logic
├── uploads/              # Temporary uploads
├── protected_images/     # Downloads
├── README.md            # Full documentation
├── requirements.txt     # Dependencies
└── run.sh              # Quick launcher
```

## API Reference

### Check Status

```bash
curl http://localhost:5000/api/status
```

### Protect an Image

```bash
curl -X POST http://localhost:5000/api/protect \
  -F "image=@photo.jpg" \
  -F "owner_name=John Doe" \
  -F "face_protection=true" \
  -F "edit_protection=true" \
  -F "watermark=true"
```

### Download Protected Image

```bash
wget http://localhost:5000/download/protected_image.jpg
```

## Customization

### Change Server Port

Edit `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=8080)  # Change 5000 to 8080
```

### Change Owner Name Default

Edit `web_app/templates/index.html`:
```html
<input type="text" id="ownerName" placeholder="e.g., John Doe" value="Your Name">
```

### Customize Colors

Edit `web_app/static/css/style.css`:
```css
--primary-color: #6366f1;    /* Change this to your brand color */
```

## Production Deployment

### Using Gunicorn

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using Docker

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY ../venv_lightweight /app/venv
COPY . /app

RUN ./venv/bin/pip install flask flask-cors werkzeug

CMD ["./venv/bin/python", "app.py"]
```

### Nginx Reverse Proxy

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Troubleshooting

### Issue: "Address already in use"
```bash
# Kill existing process
pkill -f "python app.py"
```

### Issue: "ModuleNotFoundError: No module named 'flask'"
```bash
source ../venv_lightweight/bin/activate
pip install flask flask-cors
```

### Issue: Pipeline not initializing
```bash
# Make sure lightweight_protection is set up
cd ..
./setup_lightweight.sh
cd web_app
```

### Issue: Slow processing
- This is normal - CPU processing takes 4-8 seconds
- Larger images take longer
- Consider GPU setup for batch processing

## Performance Tips

- **Single images:** 4-8 seconds (CPU)
- **Batch processing:** Queue requests
- **Memory:** Keeps only 1 image in memory at a time
- **Storage:** Auto-deletes uploads after protection

## Security Notes

✓ File type validation  
✓ Size limits enforced  
✓ Secure filename handling  
✓ Images deleted after download  

⚠️ For production:
- Enable HTTPS
- Add rate limiting
- Use authentication if needed
- Secure file storage

## Browser Compatibility

| Browser | Min Version | Status |
|---------|------------|--------|
| Chrome  | 90+        | ✅ Full |
| Firefox | 88+        | ✅ Full |
| Safari  | 14+        | ✅ Full |
| Edge    | 90+        | ✅ Full |
| Mobile  | Modern     | ✅ Full |

## Advanced Configuration

### Enable HTTPS

```python
# app.py
from flask_talisman import Talisman

Talisman(app)

app.run(
    ssl_context='adhoc',  # Requires pyopenssl
    # Or use certificates:
    # ssl_context=('cert.pem', 'key.pem')
)
```

### Add Rate Limiting

```python
# app.py
from flask_limiter import Limiter

limiter = Limiter(app)

@limiter.limit("5 per minute")
@app.route('/api/protect', methods=['POST'])
def protect_image():
    # ...
```

### Custom Error Pages

Create `templates/error.html` and add:
```python
@app.errorhandler(500)
def error_500(e):
    return render_template('error.html', error=str(e)), 500
```

## Support & Documentation

- **Full docs:** See README.md in this directory
- **Parent project:** See README.md in parent directory
- **License:** MIT (see LICENSE)

## Next Steps

1. ✅ Web app is running
2. 📸 Start protecting images
3. 📤 Share protected images on social media
4. 🔗 Optionally deploy to production
5. 📊 Monitor and gather feedback

---

**Happy protecting! 🛡️**

Questions? Check README.md or the main DeepSafe documentation.
