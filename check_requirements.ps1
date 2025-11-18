# ================================================
# DeepSafe - System Requirements Checker
# Verifies all prerequisites are installed
# ================================================

Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "  DeepSafe - Requirements Checker" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

$allGood = $true

# Check Windows Version
Write-Host "[1/8] Checking Windows version..." -ForegroundColor Yellow
$osVersion = [System.Environment]::OSVersion.Version
if ($osVersion.Major -ge 10) {
    Write-Host "  ✅ Windows $($osVersion.Major).$($osVersion.Minor)" -ForegroundColor Green
} else {
    Write-Host "  ❌ Windows 10+ required (found: $osVersion)" -ForegroundColor Red
    $allGood = $false
}

# Check Conda
Write-Host "`n[2/8] Checking Conda..." -ForegroundColor Yellow
try {
    $condaVersion = & conda --version 2>$null
    if ($condaVersion) {
        Write-Host "  ✅ $condaVersion" -ForegroundColor Green
    } else {
        Write-Host "  ❌ Conda not found" -ForegroundColor Red
        Write-Host "     Install from: https://www.anaconda.com/download" -ForegroundColor Gray
        $allGood = $false
    }
} catch {
    Write-Host "  ❌ Conda not found" -ForegroundColor Red
    $allGood = $false
}

# Check Python (any version)
Write-Host "`n[3/8] Checking Python..." -ForegroundColor Yellow
try {
    $pythonVersion = & python --version 2>$null
    if ($pythonVersion) {
        Write-Host "  ✅ $pythonVersion" -ForegroundColor Green
    } else {
        Write-Host "  ⚠️  Python not in PATH (OK if using conda)" -ForegroundColor Yellow
    }
} catch {
    Write-Host "  ⚠️  Python not found (will use conda)" -ForegroundColor Yellow
}

# Check Node.js
Write-Host "`n[4/8] Checking Node.js..." -ForegroundColor Yellow
try {
    $nodeVersion = & node --version 2>$null
    if ($nodeVersion) {
        $versionNum = [int]($nodeVersion -replace 'v(\d+)\..*', '$1')
        if ($versionNum -ge 18) {
            Write-Host "  ✅ Node.js $nodeVersion" -ForegroundColor Green
        } else {
            Write-Host "  ⚠️  Node.js $nodeVersion (18+ recommended)" -ForegroundColor Yellow
        }
    } else {
        Write-Host "  ❌ Node.js not found" -ForegroundColor Red
        Write-Host "     Install from: https://nodejs.org/" -ForegroundColor Gray
        $allGood = $false
    }
} catch {
    Write-Host "  ❌ Node.js not found" -ForegroundColor Red
    $allGood = $false
}

# Check npm
Write-Host "`n[5/8] Checking npm..." -ForegroundColor Yellow
try {
    $npmVersion = & npm --version 2>$null
    if ($npmVersion) {
        Write-Host "  ✅ npm v$npmVersion" -ForegroundColor Green
    } else {
        Write-Host "  ❌ npm not found" -ForegroundColor Red
        $allGood = $false
    }
} catch {
    Write-Host "  ❌ npm not found" -ForegroundColor Red
    $allGood = $false
}

# Check NVIDIA GPU
Write-Host "`n[6/8] Checking NVIDIA GPU..." -ForegroundColor Yellow
try {
    $nvidiaOutput = & nvidia-smi 2>$null
    if ($nvidiaOutput) {
        $gpuLine = $nvidiaOutput | Select-String "GeForce|RTX|GTX|Quadro|Tesla" | Select-Object -First 1
        if ($gpuLine) {
            Write-Host "  ✅ GPU detected: $($gpuLine.ToString().Trim())" -ForegroundColor Green
        } else {
            Write-Host "  ✅ NVIDIA GPU detected" -ForegroundColor Green
        }
    } else {
        Write-Host "  ⚠️  No NVIDIA GPU detected (CPU mode will be slow)" -ForegroundColor Yellow
    }
} catch {
    Write-Host "  ⚠️  nvidia-smi not found (GPU not detected)" -ForegroundColor Yellow
}

# Check CUDA
Write-Host "`n[7/8] Checking CUDA..." -ForegroundColor Yellow
try {
    $cudaOutput = & nvcc --version 2>$null
    if ($cudaOutput) {
        $cudaVersion = $cudaOutput | Select-String "release (\d+\.\d+)" | ForEach-Object { $_.Matches.Groups[1].Value }
        if ($cudaVersion) {
            Write-Host "  ✅ CUDA $cudaVersion" -ForegroundColor Green
        } else {
            Write-Host "  ✅ CUDA detected" -ForegroundColor Green
        }
    } else {
        Write-Host "  ⚠️  CUDA not found (GPU acceleration unavailable)" -ForegroundColor Yellow
        Write-Host "     Install from: https://developer.nvidia.com/cuda-downloads" -ForegroundColor Gray
    }
} catch {
    Write-Host "  ⚠️  CUDA not found" -ForegroundColor Yellow
}

# Check RAM
Write-Host "`n[8/8] Checking RAM..." -ForegroundColor Yellow
$ram = (Get-CimInstance Win32_PhysicalMemory | Measure-Object -Property capacity -Sum).Sum / 1GB
if ($ram -ge 8) {
    Write-Host "  ✅ $([math]::Round($ram, 1)) GB RAM" -ForegroundColor Green
} else {
    Write-Host "  ⚠️  $([math]::Round($ram, 1)) GB RAM (8GB+ recommended)" -ForegroundColor Yellow
}

# Summary
Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "  Summary" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

if ($allGood) {
    Write-Host "✅ All critical requirements met!" -ForegroundColor Green
    Write-Host "`nYou can proceed with installation:" -ForegroundColor White
    Write-Host "  1. Run: setup_all.bat" -ForegroundColor Cyan
    Write-Host "  2. Run: cd frontend && npm install" -ForegroundColor Cyan
    Write-Host "  3. See: INSTALL.md for complete steps`n" -ForegroundColor Cyan
} else {
    Write-Host "❌ Some critical requirements are missing!" -ForegroundColor Red
    Write-Host "`nPlease install missing components and run this script again.`n" -ForegroundColor Yellow
}

Write-Host "============================================`n" -ForegroundColor Cyan
