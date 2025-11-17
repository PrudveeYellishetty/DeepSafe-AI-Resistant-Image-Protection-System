# DeepSafe Web Interface

Beautiful web-based UI for protecting images with DeepSafe's multi-layer protection system.

## Features

- 🎨 **Modern UI** - Beautiful gradient design with drag-and-drop
- 📤 **Easy Upload** - Drag and drop or click to browse
- 🛡️ **Protection Options** - Choose Fawkes, PhotoGuard, and Watermark
- ⚙️ **Advanced Settings** - Customize protection strength
- 📊 **Real-time Progress** - Watch protection apply in real-time
- 🖼️ **Before/After Preview** - Compare original and protected images
- ⬇️ **Download** - Get your protected image instantly

## Quick Start

### 1. Start the Web Server

```bash
.\start_web_ui.bat
```

Or manually:
```bash
python web_ui\app.py
```

### 2. Open Your Browser

Navigate to: **http://localhost:5000**

### 3. Protect Your Images!

1. **Upload** - Drag & drop or click to select an image
2. **Choose Protections** - Select which layers to apply
3. **Configure Settings** - Adjust protection strength
4. **Protect** - Click the protect button
5. **Download** - Get your protected image!

## Protection Options

### 🎭 Fawkes - Face Identity Protection
- **Low:** Fast protection (30 iterations)
- **Medium:** Balanced (60 iterations)
- **High:** Maximum security (100 iterations) ⭐ Recommended

### 🛡️ PhotoGuard - Anti-Editing Protection
- **Low:** Fast protection (ε=4/255, 50 iterations)
- **High:** Maximum security (ε=16/255, 150 iterations) ⭐ Recommended

### 🔒 Watermark - Invisible Ownership Mark
- **Strength:** 5-20 (higher = more robust)
- **Default:** 15 ⭐ Recommended
- Includes C2PA metadata for authenticity

## Usage Examples

### Full Protection (Recommended)
```
✓ Fawkes (High)
✓ PhotoGuard (High)
✓ Watermark (Strength: 15)

Processing time: ~2-3 minutes
```

### Face Protection Only (Fast)
```
✓ Fawkes (High)
✗ PhotoGuard
✗ Watermark

Processing time: ~1 minute
```

### Anti-Editing Protection
```
✗ Fawkes
✓ PhotoGuard (High)
✓ Watermark

Processing time: ~1-2 minutes
```

## API Endpoints

### Upload Image
```
POST /upload
Content-Type: multipart/form-data

Fields:
- file: Image file (JPG, PNG, WEBP)
- owner_name: Owner name
- protection_levels[]: Array of protections
- fawkes_mode: low|mid|high
- photoguard_mode: low|high
- watermark_strength: 5-20

Response:
{
  "success": true,
  "job_id": "uuid",
  "message": "File uploaded successfully"
}
```

### Apply Protection
```
POST /protect/<job_id>
Content-Type: application/json

Body:
{
  "fawkes_mode": "high",
  "photoguard_mode": "high",
  "watermark_strength": 15.0
}

Response:
{
  "success": true,
  "job_id": "uuid",
  "processing_time": 145.2,
  "applied_protections": ["Fawkes", "PhotoGuard", "Watermark"]
}
```

### Download Protected Image
```
GET /download/<job_id>

Response: Image file (JPEG)
```

### Preview Protected Image
```
GET /preview/<job_id>

Response: Image file (JPEG)
```

### Get Metadata
```
GET /metadata/<job_id>

Response:
{
  "c2pa_version": "1.0",
  "creator": "Owner Name",
  "protection": {
    "methods": ["Fawkes", "PhotoGuard", "Watermark"],
    "timestamp": "2025-11-17T18:30:00"
  },
  "claims": {
    "identity_protected": true,
    "edit_protected": true,
    "watermarked": true
  }
}
```

## File Structure

```
web_ui/
├── app.py                    # Flask application
├── templates/
│   └── index.html           # Web interface
├── uploads/                 # Uploaded images (temp)
└── protected/               # Protected images (output)
```

## Configuration

Edit `app.py` to customize:

```python
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # Max file size
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}  # Allowed formats
```

## Browser Compatibility

- ✅ Chrome/Edge (Recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Opera

## Mobile Support

The web interface is fully responsive and works on:
- 📱 Mobile phones
- 📱 Tablets
- 💻 Desktop computers

## Security Notes

1. **Session-based:** Each user gets their own session
2. **File cleanup:** Uploaded files are stored temporarily
3. **Secure filenames:** Uses werkzeug.secure_filename
4. **Size limits:** 16MB max file size
5. **Type validation:** Only allows image files

## Troubleshooting

### Server won't start
```bash
# Install Flask if not already installed
pip install flask
```

### Upload fails
- Check file size (max 16MB)
- Verify file type (JPG, PNG, WEBP only)
- Ensure sufficient disk space

### Protection takes too long
- Large images take longer
- PhotoGuard on High mode takes 2-3 minutes
- Consider using Medium or Low mode for testing

### Can't download protected image
- Wait for protection to complete
- Check browser console for errors
- Try refreshing the page

## Advanced Usage

### Programmatic API Access

```python
import requests

# Upload image
with open('photo.jpg', 'rb') as f:
    response = requests.post('http://localhost:5000/upload', 
        files={'file': f},
        data={
            'owner_name': 'John Doe',
            'protection_levels[]': ['fawkes', 'photoguard', 'watermark']
        }
    )

job_id = response.json()['job_id']

# Apply protection
response = requests.post(f'http://localhost:5000/protect/{job_id}',
    json={
        'fawkes_mode': 'high',
        'photoguard_mode': 'high',
        'watermark_strength': 15
    }
)

# Download protected image
response = requests.get(f'http://localhost:5000/download/{job_id}')
with open('protected.jpg', 'wb') as f:
    f.write(response.content)
```

## Deployment

### Local Development
```bash
python web_ui\app.py
```

### Production (with Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 web_ui.app:app
```

### Docker (Optional)
```dockerfile
FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "web_ui/app.py"]
```

## Performance Tips

1. **Use Low/Medium modes** for faster processing during development
2. **Process multiple images** by opening multiple browser tabs
3. **Clear uploads folder** periodically to save disk space
4. **Use GPU** for faster PhotoGuard processing

## Future Enhancements

- [ ] Batch upload (multiple images)
- [ ] Progress streaming (real-time logs)
- [ ] User accounts and history
- [ ] Image comparison slider
- [ ] Attack verification integration
- [ ] Mobile app version

---

**Made with 🛡️ by DeepSafe Team**

**For hackathon demos and production use!**
