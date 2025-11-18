# DeepSafe - GitHub Push Verification Script
# Run this to see exactly what will be pushed to GitHub

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  DeepSafe - GitHub Push Verification" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Navigate to project directory
$projectPath = "c:\Users\varik\OneDrive\Desktop\DeefSafe_conda"
Set-Location $projectPath

Write-Host "📂 Project Path: $projectPath`n" -ForegroundColor Green

# Check if git is initialized
if (-not (Test-Path ".git")) {
    Write-Host "❌ Git not initialized!" -ForegroundColor Red
    Write-Host "Run: git init" -ForegroundColor Yellow
    exit
}

Write-Host "✅ Git initialized`n" -ForegroundColor Green

# Check git status
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "📋 Files to be committed:" -ForegroundColor Yellow
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`n" -ForegroundColor Cyan

# Count files
$stagedFiles = git diff --cached --name-only
$untrackedFiles = git ls-files --others --exclude-standard
$allFiles = git ls-files

Write-Host "📊 Statistics:" -ForegroundColor Green
Write-Host "   Tracked files: $($allFiles.Count)" -ForegroundColor White
Write-Host "   Staged files: $($stagedFiles.Count)" -ForegroundColor White
Write-Host "   Untracked files: $($untrackedFiles.Count)`n" -ForegroundColor White

# Show file tree
Write-Host "🌳 Repository Structure (tracked files):" -ForegroundColor Yellow
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`n" -ForegroundColor Cyan

$files = git ls-files | Sort-Object
$folders = @{}

foreach ($file in $files) {
    $folder = Split-Path $file -Parent
    if ($folder -eq "") { $folder = "📄 Root" }
    if (-not $folders.ContainsKey($folder)) {
        $folders[$folder] = @()
    }
    $folders[$folder] += $file
}

foreach ($folder in $folders.Keys | Sort-Object) {
    $count = $folders[$folder].Count
    Write-Host "📁 $folder ($count files)" -ForegroundColor Cyan
}

Write-Host ""

# Check for excluded files
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "🚫 Excluded files (will NOT be pushed):" -ForegroundColor Yellow
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`n" -ForegroundColor Cyan

$excluded = git ls-files --others --ignored --exclude-standard

if ($excluded) {
    $excludedCount = ($excluded | Measure-Object).Count
    Write-Host "Found $excludedCount excluded files" -ForegroundColor Red
    Write-Host "First 20 excluded files:" -ForegroundColor Gray
    $excluded | Select-Object -First 20 | ForEach-Object {
        Write-Host "   ❌ $_" -ForegroundColor DarkGray
    }
} else {
    Write-Host "✅ No excluded files found (or all already ignored)" -ForegroundColor Green
}

Write-Host ""

# Check for large files
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "📦 Large files check:" -ForegroundColor Yellow
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`n" -ForegroundColor Cyan

$largeFiles = git ls-files | Where-Object {
    Test-Path $_ -PathType Leaf
} | ForEach-Object {
    $size = (Get-Item $_).Length
    if ($size -gt 1MB) {
        [PSCustomObject]@{
            File = $_
            SizeMB = [math]::Round($size / 1MB, 2)
        }
    }
} | Sort-Object SizeMB -Descending

if ($largeFiles) {
    Write-Host "⚠️  Large files found (>1MB):" -ForegroundColor Yellow
    $largeFiles | ForEach-Object {
        Write-Host "   📦 $($_.SizeMB) MB - $($_.File)" -ForegroundColor Yellow
    }
    Write-Host "`n⚠️  WARNING: GitHub has a 100MB file limit!" -ForegroundColor Red
} else {
    Write-Host "✅ No large files (all < 1MB)" -ForegroundColor Green
}

Write-Host ""

# Check for sensitive patterns
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "🔒 Sensitive data check:" -ForegroundColor Yellow
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`n" -ForegroundColor Cyan

$sensitivePatterns = @("password", "api_key", "secret", "token", "private_key")
$foundSensitive = $false

foreach ($pattern in $sensitivePatterns) {
    $results = git grep -i $pattern 2>$null
    if ($results) {
        $foundSensitive = $true
        Write-Host "⚠️  Found '$pattern' in:" -ForegroundColor Yellow
        $results | Select-Object -First 5 | ForEach-Object {
            Write-Host "   $_" -ForegroundColor Gray
        }
    }
}

if (-not $foundSensitive) {
    Write-Host "✅ No sensitive patterns found" -ForegroundColor Green
}

Write-Host ""

# Check for personal images
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "🖼️  Image files check:" -ForegroundColor Yellow
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`n" -ForegroundColor Cyan

$imageFiles = git ls-files | Where-Object { $_ -match '\.(jpg|jpeg|png|gif|webp)$' }

if ($imageFiles) {
    Write-Host "⚠️  Found $($imageFiles.Count) image files:" -ForegroundColor Yellow
    $imageFiles | ForEach-Object {
        Write-Host "   🖼️  $_" -ForegroundColor Gray
    }
    Write-Host "`n⚠️  Verify these are not personal/sensitive images!" -ForegroundColor Red
} else {
    Write-Host "✅ No image files tracked (good for privacy)" -ForegroundColor Green
}

Write-Host ""

# Repository size
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "📊 Repository size:" -ForegroundColor Yellow
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`n" -ForegroundColor Cyan

$totalSize = 0
git ls-files | Where-Object { Test-Path $_ } | ForEach-Object {
    $totalSize += (Get-Item $_).Length
}

$sizeMB = [math]::Round($totalSize / 1MB, 2)

Write-Host "Total size: $sizeMB MB" -ForegroundColor White

if ($sizeMB -lt 50) {
    Write-Host "✅ Size is good for GitHub (< 50MB)" -ForegroundColor Green
} elseif ($sizeMB -lt 100) {
    Write-Host "⚠️  Size is acceptable but large (50-100MB)" -ForegroundColor Yellow
} else {
    Write-Host "❌ Size is too large for GitHub (> 100MB)" -ForegroundColor Red
}

Write-Host ""

# Final checklist
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "✅ Pre-Push Checklist:" -ForegroundColor Yellow
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`n" -ForegroundColor Cyan

$checklist = @(
    @{Item = "Git initialized"; Check = (Test-Path ".git")},
    @{Item = "README.md exists"; Check = (Test-Path "README.md")},
    @{Item = "LICENSE exists"; Check = (Test-Path "LICENSE")},
    @{Item = ".gitignore exists"; Check = (Test-Path ".gitignore")},
    @{Item = "requirements.txt exists"; Check = (Test-Path "requirements.txt")},
    @{Item = "Frontend package.json exists"; Check = (Test-Path "frontend/package.json")},
    @{Item = "No large files (>50MB)"; Check = ($sizeMB -lt 50)},
    @{Item = "No node_modules tracked"; Check = -not (git ls-files | Where-Object { $_ -match "node_modules" })},
    @{Item = "No __pycache__ tracked"; Check = -not (git ls-files | Where-Object { $_ -match "__pycache__" })}
)

foreach ($item in $checklist) {
    if ($item.Check) {
        Write-Host "   ✅ $($item.Item)" -ForegroundColor Green
    } else {
        Write-Host "   ❌ $($item.Item)" -ForegroundColor Red
    }
}

Write-Host ""

# Git remote check
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "🌐 Git remote:" -ForegroundColor Yellow
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`n" -ForegroundColor Cyan

$remote = git remote -v 2>$null

if ($remote) {
    Write-Host "Current remote:" -ForegroundColor Green
    Write-Host $remote
} else {
    Write-Host "⚠️  No remote configured yet" -ForegroundColor Yellow
    Write-Host "Add remote with:" -ForegroundColor White
    Write-Host "   git remote add origin https://github.com/YOUR_USERNAME/DeepSafe.git" -ForegroundColor Cyan
}

Write-Host ""

# Summary
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "📋 Summary:" -ForegroundColor Yellow
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`n" -ForegroundColor Cyan

Write-Host "Ready to push: " -NoNewline
if ($sizeMB -lt 100 -and (Test-Path "LICENSE") -and (Test-Path "README.md")) {
    Write-Host "✅ YES" -ForegroundColor Green
    Write-Host "`nNext steps:" -ForegroundColor Yellow
    Write-Host "   1. git add ." -ForegroundColor Cyan
    Write-Host "   2. git commit -m `"Initial commit`"" -ForegroundColor Cyan
    Write-Host "   3. git remote add origin https://github.com/YOUR_USERNAME/DeepSafe.git" -ForegroundColor Cyan
    Write-Host "   4. git branch -M main" -ForegroundColor Cyan
    Write-Host "   5. git push -u origin main" -ForegroundColor Cyan
} else {
    Write-Host "❌ NO - Fix issues above first" -ForegroundColor Red
}

Write-Host "`n========================================`n" -ForegroundColor Cyan
