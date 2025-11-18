# DeepSafe - Quick Start Guide

## 🚀 Getting Started in 3 Minutes

### Prerequisites
- **Node.js** 18.x or higher ([Download](https://nodejs.org/))
- **Python** 3.9+ with Flask backend already set up

### Step 1: Install Frontend Dependencies

Open PowerShell in the project root and run:

```powershell
cd frontend
npm install
npm install tailwindcss-animate
```

**Or** use the automated installer:
```powershell
.\install_frontend.bat
```

---

### Step 2: Start the Backend Server

Open a **separate PowerShell window**:

```powershell
# Activate your conda environment
conda activate deepsafe_env

# Start Flask backend
python web_ui/app.py
```

The backend should be running on `http://localhost:5000`

---

### Step 3: Start the Frontend Dev Server

In your original PowerShell window (inside `frontend/` folder):

```powershell
npm run dev
```

**Or** use the launcher script:
```powershell
cd ..
.\start_frontend.bat
```

The frontend will start on `http://localhost:3000`

---

### Step 4: Open Your Browser

Navigate to **`http://localhost:3000`** and enjoy the new UI! 🎉

---

## 📁 Project Structure

```
DeepSafe_conda/
├── frontend/                    # Next.js Frontend
│   ├── app/                    # App Router pages
│   │   ├── page.tsx           # Home page
│   │   ├── upload/            # Upload page
│   │   ├── processing/        # Processing status page
│   │   ├── result/            # Result with comparison
│   │   ├── analyze/           # Analysis view (TODO)
│   │   ├── verify/            # Verification page (TODO)
│   │   └── dashboard/         # Dashboard page (TODO)
│   ├── components/            # React components
│   │   ├── layout/           # Navbar, Footer
│   │   ├── home/             # Hero, Features, HowItWorks, CTA
│   │   ├── upload/           # UploadBox, ProtectionToggles
│   │   ├── processing/       # ProcessingTimeline
│   │   └── result/           # ImageComparison
│   ├── lib/                  # Utilities
│   │   ├── api.ts           # API client
│   │   └── utils.ts         # Helper functions
│   └── public/              # Static assets
│
├── web_ui/                  # Flask Backend (existing)
│   ├── app.py              # Main Flask app
│   └── templates/          # Old templates (can be removed later)
│
├── orchestrator/           # Protection pipeline
├── protection_modules/     # Fawkes, PhotoGuard, etc.
└── verification/           # C2PA verification
```

---

## 🎯 User Flow

1. **Home Page** → Click "Protect Your Image"
2. **Upload Page** → Drag & drop image, configure protection layers
3. **Processing Page** → Real-time progress with animated timeline
4. **Result Page** → Before/after comparison slider, download button
5. **Analysis Page** (optional) → View detailed metrics per protection layer

---

## 🛠️ Available Commands

```powershell
# Install dependencies
npm install

# Run development server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Run linter
npm run lint
```

---

## 🔧 Configuration

### API Proxy
The Next.js frontend automatically proxies `/api/*` requests to Flask backend (`localhost:5000`). This is configured in `next.config.js`:

```javascript
async rewrites() {
  return [
    {
      source: '/api/:path*',
      destination: 'http://localhost:5000/api/:path*',
    },
  ];
}
```

### Environment Variables
Create `.env.local` (copy from `.env.local.example`):

```bash
NEXT_PUBLIC_API_URL=http://localhost:5000
```

---

## 🚨 Troubleshooting

### Port Already in Use
```powershell
# Find process using port 3000
netstat -ano | findstr :3000

# Kill process
taskkill /PID <process_id> /F
```

### Module Not Found
```powershell
# Clear cache and reinstall
rm -rf node_modules
rm package-lock.json
npm install
```

### Flask Backend Not Running
Make sure Flask is running on port 5000 before starting Next.js. Check:
```powershell
curl http://localhost:5000
```

---

## 📦 What's Included

✅ **Completed Pages:**
- Home page with Hero, Features, How It Works, CTA
- Upload page with drag-and-drop and protection toggles
- Processing page with real-time progress polling
- Result page with before/after slider

⚠️ **TODO (Not Yet Implemented):**
- Analysis page (module-specific visualizations)
- Verify page (C2PA verification)
- Dashboard page (stats and history)

---

## 🎨 Tech Stack

- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe development
- **TailwindCSS** - Utility-first styling
- **ShadCN UI** - Beautiful component library
- **Framer Motion** - Smooth animations
- **Axios** - HTTP client
- **React Dropzone** - Drag-and-drop file upload
- **React Compare Image** - Before/after slider

---

## 🚀 Production Deployment

### Build the Frontend
```powershell
npm run build
npm start  # Runs on port 3000
```

### Deploy to Vercel (Recommended)
1. Push code to GitHub
2. Import project to Vercel
3. Set environment variable: `NEXT_PUBLIC_API_URL=https://your-backend-url.com`
4. Deploy!

---

## 📝 Notes

- **ESLint errors** are normal until you run `npm install`
- **Backend must run on port 5000** for API proxy to work
- **Drag-and-drop** supports PNG, JPG, JPEG, WEBP
- **Real-time polling** updates every 1 second during processing

---

## 💡 Tips

1. **Keep both servers running**: Flask (5000) + Next.js (3000)
2. **Use Chrome DevTools** to inspect network requests
3. **Check browser console** for detailed error messages
4. **Restart dev server** after modifying `next.config.js`

---

## 🎉 You're All Set!

The new UI should now be running with smooth animations, real-time progress tracking, and a beautiful interface. Enjoy! 🚀
