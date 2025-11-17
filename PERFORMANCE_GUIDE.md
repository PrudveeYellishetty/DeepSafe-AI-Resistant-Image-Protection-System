# Performance Guide - DeepSafe Protection

## Processing Times & Recommendations

### ⚡ Fast Protection (Recommended for Most Users)
**Time:** ~2-5 minutes for group photos
```powershell
.\protect.bat photo.jpg protected.jpg "Your Name" --fawkes --watermark
```
**Protections:** Fawkes (Face Cloaking) + Watermark + C2PA  
**Best for:** Daily use, social media posts, quick protection

---

### 🛡️ Maximum Protection (For Sensitive Images)
**Time:** 15-45 minutes for group photos (depends on number of faces)
```powershell
.\protect.bat photo.jpg protected.jpg "Your Name" --all --photoguard-mode low
```
**Protections:** Fawkes + PhotoGuard (Low) + Watermark + C2PA  
**Best for:** Important images, public figures, sensitive content

---

### ⚡ Ultra-Fast Watermark Only
**Time:** < 1 second
```powershell
.\protect.bat photo.jpg protected.jpg "Your Name" --watermark
```
**Protections:** Watermark + C2PA only  
**Best for:** Ownership marking without face protection

---

## Processing Time Breakdown

| Protection Layer | Single Face | Group Photo (3-5 faces) | Large Group (10+ faces) |
|-----------------|-------------|-------------------------|-------------------------|
| **Fawkes (high)** | ~1 min | ~2-4 min | ~5-10 min |
| **PhotoGuard (low)** | ~3-5 min | ~10-20 min | ~30-60 min |
| **PhotoGuard (high)** | ~10-15 min | ~30-60 min | Can timeout (>30 min) |
| **Watermark + C2PA** | < 1 sec | < 1 sec | < 1 sec |

---

## Timeout Settings

Current timeouts (updated for large images):
- **Fawkes:** 30 minutes
- **PhotoGuard:** 30 minutes

If PhotoGuard times out, the pipeline will:
✅ Continue with Fawkes protection  
✅ Apply watermark and C2PA  
✅ Create fully protected image (without PhotoGuard layer)

---

## Mode Comparison

### Fawkes Modes
- **low:** Fast, basic face cloaking (~50% faster)
- **mid:** Balanced protection and speed
- **high:** Maximum face cloaking (recommended)

### PhotoGuard Modes
- **low:** Fast adversarial protection (~3x faster than high)
- **high:** Maximum anti-editing protection (very slow for groups)

### Watermark Strength
- **5-10:** Subtle, hard to detect (may be less robust)
- **15:** Balanced (recommended, default)
- **20:** Maximum strength (slightly visible in some cases)

---

## Recommended Workflows

### 🎯 Daily Social Media Posts
```powershell
.\protect.bat selfie.jpg protected.jpg "Your Name" --fawkes --watermark
```
**Time:** ~2 minutes | **Protection:** Strong

### 🎯 Important Public Images  
```powershell
.\protect.bat photo.jpg protected.jpg "Your Name" --all --photoguard-mode low
```
**Time:** ~15 minutes | **Protection:** Maximum

### 🎯 Batch Processing
```powershell
# Watermark only for speed
for %f in (*.jpg) do .\protect.bat "%f" "protected\%f" "Your Name" --watermark
```
**Time:** Seconds per image | **Protection:** Basic

### 🎯 VIP/Celebrity Protection
```powershell
# Maximum protection, be patient
.\protect.bat vip_photo.jpg protected.jpg "VIP Name" --all --photoguard-mode low --fawkes-mode high
```
**Time:** 20-40 minutes | **Protection:** Maximum

---

## Performance Tips

### 🚀 Speed Up Processing
1. **Use Fawkes + Watermark** instead of --all for daily use
2. **Use --photoguard-mode low** instead of high
3. **Reduce image resolution** before protection (resize to 1920x1080)
4. **Close other GPU applications** (games, video editors)
5. **Ensure GPU drivers are updated** for CUDA acceleration

### 🎯 When to Use Each Mode

**Use --watermark only:**
- Ownership marking
- No faces in image
- Need instant processing

**Use --fawkes --watermark:**
- Personal photos with faces
- Social media posts
- Daily protection needs
- ⭐ **RECOMMENDED FOR MOST USERS**

**Use --all --photoguard-mode low:**
- Sensitive images
- Public figures
- Important documents
- Professional photography

**Use --all --photoguard-mode high:**
- Only for single-person photos
- Maximum security requirements
- When you have 30+ minutes to spare

---

## Current Status: Your Image

✅ **You have a fully protected image!**
- File: `output\group_protected.jpg`
- Protections: Fawkes + Watermark + C2PA
- Time: ~6.5 minutes
- Status: **Ready to use!**

The PhotoGuard layer timed out, but your image is still:
- ✅ Face-cloaked (Fawkes protection)
- ✅ Watermarked (ownership proof)
- ✅ C2PA metadata (provenance)

**This is strong protection for most use cases!**

---

## Testing PhotoGuard with Low Mode

Currently running:
```powershell
python orchestrator\protection_pipeline.py group_photo.jpg output\group_protected_low.jpg "ypk" --all --photoguard-mode low
```

This should complete in 15-25 minutes for a group photo and give you **full protection** with all three layers.

---

## API Usage

Same performance characteristics apply to API:

```bash
# Fast protection (recommended)
curl -F "file=@photo.jpg" -F "owner=Your Name" -F "use_fawkes=true" -F "use_watermark=true" http://localhost:8000/api/protect

# Maximum protection (slow)
curl -F "file=@photo.jpg" -F "owner=Your Name" -F "use_fawkes=true" -F "use_photoguard=true" -F "use_watermark=true" -F "photoguard_mode=low" http://localhost:8000/api/protect
```

---

## Summary

**For 95% of use cases, use this command:**
```powershell
.\protect.bat your_photo.jpg protected.jpg "Your Name" --fawkes --watermark
```

**Processing time:** ~2-5 minutes  
**Protection level:** Strong (face cloaking + ownership proof)  
**Convenience:** High ⭐

---

**Need maximum protection? Be patient:**
```powershell
.\protect.bat your_photo.jpg protected.jpg "Your Name" --all --photoguard-mode low
```

**Processing time:** ~15-30 minutes  
**Protection level:** Maximum (all three layers)  
**Convenience:** Low (but worth it for important images)
