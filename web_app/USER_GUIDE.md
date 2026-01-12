# DeepSafe Web Application - User Guide

## 🌐 What is the Web Interface?

The Flask web application provides a user-friendly website where anyone can:
1. Upload an image from their computer
2. Choose protection options
3. Get a protected image in seconds
4. Download and use it immediately

**No command line needed!** Everything is done through a web browser.

## 📋 System Architecture

```
┌─────────────────────────────────────────────┐
│         User's Web Browser                   │
│  (Chrome, Firefox, Safari, etc.)            │
│  - Drag & drop upload                       │
│  - Protection configuration                 │
│  - Progress tracking                        │
│  - Download protected image                 │
└────────────────┬────────────────────────────┘
                 │ HTTP/HTTPS
                 ↓
┌─────────────────────────────────────────────┐
│     Flask Web Server (app.py)                │
│  - Receives uploads                         │
│  - Validates files                          │
│  - API endpoints                            │
│  - File management                          │
└────────────────┬────────────────────────────┘
                 │
                 ↓
┌─────────────────────────────────────────────┐
│  DeepSafe Protection Pipeline                │
│  (lightweight_protection/)                   │
│  - Anti-Deepfake (faces)                    │
│  - Anti-Editing (pixels)                    │
│  - Watermarking (invisible)                 │
└────────────────┬────────────────────────────┘
                 │
                 ↓
┌─────────────────────────────────────────────┐
│      Protected Image (Ready to Download)     │
└─────────────────────────────────────────────┘
```

## 🎨 User Interface Overview

### Main Page Layout

```
╔═══════════════════════════════════════════╗
║  🛡️ DeepSafe                   [● Online] ║
║  Protect Your Photos from AI Deepfakes    ║
╠═══════════════════════════════════════════╣
║                                           ║
║  Upload & Protect Your Image              ║
║  Fast • Lightweight • Effective Protection║
║                                           ║
║  ┌─────────────────────────────────────┐ ║
║  │  📸  Drag & Drop Image Here         │ ║
║  │       or click to browse            │ ║
║  └─────────────────────────────────────┘ ║
║                                           ║
║  Features:                                ║
║  ✅ ⚡ Fast Processing                  ║
║  ✅ 🎯 Multi-Layer Protection          ║
║  ✅ 🔒 Privacy Focused                 ║
║  ✅ 📱 Universal Format                ║
║                                           ║
║  How It Works:                            ║
║  ① Upload Image → ② Configure → ③ Get   ║
║                                           ║
║  FAQ & Support                            ║
║  [Details & answers below]                ║
║                                           ║
╚═══════════════════════════════════════════╝
```

### Upload Flow

```
Step 1: Select/Drag Image
         ↓
Step 2: View Preview & Details
         ↓
Step 3: Configure Protection
         ├─ Owner Name [Input]
         ├─ 🎭 Anti-Deepfake [Toggle]
         ├─ ✏️ Anti-Editing [Toggle]
         └─ 🔖 Watermark [Toggle]
         ↓
Step 4: Click "Protect Image"
         ↓
Step 5: Processing... [Progress Bar]
         ↓
Step 6: Download Protected Image
         ↓
Step 7: Share or Save
```

## 🎯 Features Explanation

### 1. File Upload
- **Drag & Drop:** Drag image directly onto the page
- **Browse:** Click to select from computer
- **Preview:** See thumbnail of selected image
- **Validation:** Only images allowed, max 50MB

Supported formats:
- JPG / JPEG
- PNG
- BMP
- GIF
- TIFF

### 2. Protection Layers

#### 🎭 Anti-Deepfake Protection
**What it does:**
- Detects faces in your image
- Adds subtle modifications to facial features
- Makes the face unsuitable for deepfake generation
- Maintains visual quality

**Prevents:**
- DeepFaceLab deepfakes
- FaceSwap attacks
- Face2Face manipulation
- AI face generation

#### ✏️ Anti-Editing Protection
**What it does:**
- Modifies pixels in imperceptible ways
- Makes AI editing tools fail or produce artifacts
- Prevents content-aware inpainting
- Blocks generative inpainting

**Prevents:**
- Stable Diffusion inpainting
- DALL-E editing
- Photoshop neural filters
- Other AI editing tools

#### 🔖 Watermark
**What it does:**
- Embeds invisible ownership watermark
- Survives compression and resizing
- Can be detected to prove ownership
- Stores owner information

**Benefits:**
- Proof of original creation
- Copyright protection
- Ownership verification
- Detectable by tools

### 3. Customization

**Owner Name:**
- Added to watermark
- Stored in image metadata
- Helps identify original creator

**Custom Watermark Text:**
- Optional additional text
- Embedded in image
- Survives compression

**Toggle Protections:**
- Choose which layers to apply
- Customize for your needs
- Adjust strength per layer

### 4. Processing & Download

**Live Progress:**
- Real-time progress bar
- Processing time estimate
- Visual feedback

**Instant Download:**
- Direct download when complete
- No email required
- No registration needed

**Auto Cleanup:**
- Original uploaded image deleted
- Server stores nothing permanently
- Privacy-first approach

## 📊 Protection Strength Settings

The application uses optimized default settings, but can be customized:

```
Anti-Deepfake Strength:   0.04 (recommended: 0.02-0.06)
Anti-Editing Strength:    0.025 (recommended: 0.01-0.04)
Watermark Strength:       12.0 (recommended: 8-20)
```

**Lower values** = less noticeable, less effective  
**Higher values** = more noticeable, more effective

## ⏱️ Processing Timeline

```
Time    Event
────────────────────────────────
0s      User clicks "Protect"
1s      File sent to server
2-3s    Anti-deepfake processing
3-4s    Anti-editing processing
4-6s    Watermark embedding
6-7s    File saved & ready
7s      Download link appears
8s      User downloads file
```

**Total time:** 4-8 seconds per image

## 🔒 Privacy & Security

### What Happens to Your Images?

1. **Upload:** Image uploaded to server temporarily
2. **Processing:** Image processed by protection pipeline
3. **Protection:** Modifications applied to image
4. **Download:** Protected image available for download
5. **Cleanup:** Original image automatically deleted
6. **Retention:** Protected image kept for 1 hour (configurable)

### No Data Stored
- ✅ No image backups
- ✅ No metadata logging
- ✅ No user tracking
- ✅ No external uploads
- ✅ Local processing only

### Security Features
- ✅ File type validation
- ✅ File size limits
- ✅ Secure filename handling
- ✅ CORS protection
- ✅ Error handling

## 🚀 Getting Started

### Requirements
- Modern web browser
- Internet connection
- Image file (JPG, PNG, BMP, GIF, TIFF)
- 50MB or less

### Basic Steps

1. **Open Website**
   ```
   http://localhost:5000
   ```

2. **Upload Image**
   - Drag and drop, or
   - Click to browse

3. **Configure Options**
   - Enter your name
   - Choose protections
   - (Optional) Custom watermark

4. **Click "Protect Image"**
   - Wait 4-8 seconds
   - See progress bar

5. **Download**
   - Click download button
   - File saves to computer

6. **Share**
   - Upload to social media
   - Send to friends
   - Use online

## 🎯 Use Cases

### Protecting Personal Photos
```
1. Take photo with phone
2. Upload to DeepSafe
3. Download protected version
4. Share on Instagram/Facebook
```

### Protecting Artwork
```
1. Export artwork as image
2. Protect with DeepSafe
3. Download
4. Share on portfolio/Dribbble
```

### Content Creator Protection
```
1. Screenshot or export
2. Protect with DeepSafe
3. Download
4. Post on Twitter/TikTok/YouTube
```

### Professional Use
```
1. Export document/presentation
2. Protect with DeepSafe
3. Download
4. Share securely
```

## ⚙️ Advanced Configuration

### For Website Administrators

#### Change Port
Edit `app.py`:
```python
app.run(port=8080)  # Instead of 5000
```

#### Increase File Size Limit
Edit `app.py`:
```python
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB instead of 50MB
```

#### Adjust Protection Strength
Edit `app.py`:
```python
pipeline = LightweightPipeline(
    face_strength=0.06,        # Stronger
    edit_strength=0.04,        # Stronger
    watermark_strength=15.0    # Stronger
)
```

#### Enable/Disable Debug Mode
Edit `app.py`:
```python
app.run(debug=False)  # For production
```

## 📱 Browser Compatibility

| Browser | Version | Status |
|---------|---------|--------|
| Chrome  | 90+     | ✅ Full support |
| Firefox | 88+     | ✅ Full support |
| Safari  | 14+     | ✅ Full support |
| Edge    | 90+     | ✅ Full support |
| Opera   | 76+     | ✅ Full support |
| Mobile  | Modern  | ✅ Full support |

## ❓ Common Questions

### Q: Is my image stored on the server?
**A:** No. Images are processed and automatically deleted. Only the protected version is available for download temporarily.

### Q: Will the protected image look different?
**A:** Minimal changes. Protection is designed to be imperceptible to human eyes while effective against AI tools.

### Q: How long does processing take?
**A:** Typically 4-8 seconds on CPU hardware, depending on image size.

### Q: Can I protect multiple images?
**A:** Yes, one at a time. Upload, protect, download, then upload the next.

### Q: What if I need batch processing?
**A:** Contact support for bulk protection options.

### Q: Does this work on mobile?
**A:** Yes, the interface is fully responsive and works on phones and tablets.

### Q: Can I automate this?
**A:** Yes, use the REST API endpoints in your applications.

### Q: What formats does it support?
**A:** JPG, JPEG, PNG, BMP, GIF, and TIFF. Max 50MB each.

### Q: Is it really free?
**A:** Yes! DeepSafe is open source and free to use.

## 🆘 Troubleshooting

### Upload Button Not Working
- Check file type (must be image)
- Check file size (<50MB)
- Try different browser

### Processing Takes Too Long
- This is normal (4-8 seconds)
- Larger images take longer
- CPU processing is slower than GPU

### Download Link Doesn't Appear
- Wait for progress bar to complete
- Check internet connection
- Try refreshing page

### Can't Connect to Website
- Check if server is running
- Verify URL (http://localhost:5000)
- Check firewall settings

## 📞 Support

For issues:
1. Check FAQ section above
2. Read README.md in web_app directory
3. Check IMPLEMENTATION.md for technical details
4. Refer to main DeepSafe documentation

---

**Ready to protect your images? 🛡️**

Visit: **http://localhost:5000**
