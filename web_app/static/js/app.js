/**
 * DeepSafe Web App - JavaScript
 * Handles file upload, image protection, and UI interactions
 */

// DOM Elements - Protection Tab
const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const fileInfo = document.getElementById('fileInfo');
const protectionOptions = document.getElementById('protectionOptions');
const actionButtons = document.getElementById('actionButtons');
const progressContainer = document.getElementById('progressContainer');
const errorMessage = document.getElementById('errorMessage');
const successMessage = document.getElementById('successMessage');
const statusBadge = document.getElementById('statusBadge');

// DOM Elements - Verification Tab
const verifyUploadArea = document.getElementById('verifyUploadArea');
const verifyFileInput = document.getElementById('verifyFileInput');
const verifyFileInfo = document.getElementById('verifyFileInfo');
const verifyActionButtons = document.getElementById('verifyActionButtons');
const verifyProgressContainer = document.getElementById('verifyProgressContainer');
const verificationResults = document.getElementById('verificationResults');

// Form Elements
const ownerNameInput = document.getElementById('ownerName');
const faceProtectionCheckbox = document.getElementById('faceProtection');
const editProtectionCheckbox = document.getElementById('editProtection');
const watermarkCheckbox = document.getElementById('watermark');
const watermarkTextInput = document.getElementById('watermarkText');

// Button Elements - Protection
const protectBtn = document.getElementById('protectBtn');
const cancelBtn = document.getElementById('cancelBtn');
const changeFileBtn = document.getElementById('changeFileBtn');
const downloadBtn = document.getElementById('downloadBtn');
const newUploadBtn = document.getElementById('newUploadBtn');

// Button Elements - Verification
const verifyBtn = document.getElementById('verifyBtn');
const verifyCancelBtn = document.getElementById('verifyCancelBtn');
const verifyChangeFileBtn = document.getElementById('verifyChangeFileBtn');
const verifyNewUploadBtn = document.getElementById('verifyNewUploadBtn');

// Tab Elements
const protectTabBtn = document.getElementById('protectTabBtn');
const verifyTabBtn = document.getElementById('verifyTabBtn');
const protectTab = document.getElementById('protectTab');
const verifyTab = document.getElementById('verifyTab');

// Variables
let selectedFile = null;
let protectedImageUrl = null;
let verifySelectedFile = null;
let activeTab = 'protect';

/**
 * Initialize the application
 */
function init() {
    // Set up event listeners for protection tab
    uploadArea.addEventListener('click', () => fileInput.click());
    uploadArea.addEventListener('dragover', handleDragOver);
    uploadArea.addEventListener('dragleave', handleDragLeave);
    uploadArea.addEventListener('drop', handleDrop);

    fileInput.addEventListener('change', handleFileSelect);
    protectBtn.addEventListener('click', handleProtectClick);
    cancelBtn.addEventListener('click', resetForm);
    changeFileBtn.addEventListener('click', resetForm);
    downloadBtn.addEventListener('click', downloadProtectedImage);
    newUploadBtn.addEventListener('click', resetForm);

    // Set up event listeners for verification tab
    verifyUploadArea.addEventListener('click', () => verifyFileInput.click());
    verifyUploadArea.addEventListener('dragover', handleVerifyDragOver);
    verifyUploadArea.addEventListener('dragleave', handleVerifyDragLeave);
    verifyUploadArea.addEventListener('drop', handleVerifyDrop);

    verifyFileInput.addEventListener('change', handleVerifyFileSelect);
    verifyBtn.addEventListener('click', handleVerifyClick);
    verifyCancelBtn.addEventListener('click', resetVerifyForm);
    verifyChangeFileBtn.addEventListener('click', resetVerifyForm);
    verifyNewUploadBtn.addEventListener('click', resetVerifyForm);

    // Set up tab switching
    protectTabBtn.addEventListener('click', () => switchTab('protect'));
    verifyTabBtn.addEventListener('click', () => switchTab('verify'));

    // Check API status on load
    checkApiStatus();
}

/**
 * Check if API is online
 */
async function checkApiStatus() {
    try {
        const response = await fetch('/api/status');
        const data = await response.json();

        if (data.pipeline_ready && data.verifier_ready) {
            statusBadge.innerHTML = `
                <span class="status-dot"></span>
                <span class="status-text">Online</span>
            `;
        } else if (data.pipeline_ready || data.verifier_ready) {
            statusBadge.innerHTML = `
                <span class="status-dot" style="background-color: #f59e0b;"></span>
                <span class="status-text">Partially Ready...</span>
            `;
        } else {
            statusBadge.innerHTML = `
                <span class="status-dot" style="background-color: #f59e0b;"></span>
                <span class="status-text">Loading...</span>
            `;
        }
    } catch (error) {
        console.error('Error checking API status:', error);
        statusBadge.innerHTML = `
            <span class="status-dot" style="background-color: #ef4444;"></span>
            <span class="status-text">Offline</span>
        `;
    }
}

/**
 * Switch between tabs
 */
function switchTab(tab) {
    activeTab = tab;
    
    if (tab === 'protect') {
        protectTabBtn.classList.add('active');
        verifyTabBtn.classList.remove('active');
        protectTab.classList.add('active');
        verifyTab.classList.remove('active');
    } else if (tab === 'verify') {
        verifyTabBtn.classList.add('active');
        protectTabBtn.classList.remove('active');
        verifyTab.classList.add('active');
        protectTab.classList.remove('active');
    }
}

/**
 * Handle drag over event
 */
function handleDragOver(e) {
    e.preventDefault();
    e.stopPropagation();
    uploadArea.classList.add('dragover');
}

/**
 * Handle drag leave event
 */
function handleDragLeave(e) {
    e.preventDefault();
    e.stopPropagation();
    uploadArea.classList.remove('dragover');
}

/**
 * Handle drop event
 */
function handleDrop(e) {
    e.preventDefault();
    e.stopPropagation();
    uploadArea.classList.remove('dragover');

    const files = e.dataTransfer.files;
    if (files.length > 0) {
        fileInput.files = files;
        handleFileSelect();
    }
}

/**
 * Handle file selection
 */
function handleFileSelect() {
    const file = fileInput.files[0];

    if (!file) return;

    // Validate file type
    const allowedTypes = ['image/jpeg', 'image/png', 'image/bmp', 'image/gif', 'image/tiff'];
    if (!allowedTypes.includes(file.type)) {
        showError('File type not supported. Please upload JPG, PNG, BMP, GIF, or TIFF.');
        return;
    }

    // Validate file size (50MB)
    if (file.size > 50 * 1024 * 1024) {
        showError('File too large. Maximum size is 50MB.');
        return;
    }

    selectedFile = file;
    displayFileInfo(file);
}

/**
 * Display file information
 */
function displayFileInfo(file) {
    // Hide upload area
    uploadArea.style.display = 'none';

    // Show file info
    fileInfo.style.display = 'flex';
    document.getElementById('fileName').textContent = file.name;
    document.getElementById('fileSize').textContent = formatFileSize(file.size);
    document.getElementById('fileType').textContent = file.type || 'Unknown';

    // Show file preview
    const reader = new FileReader();
    reader.onload = (e) => {
        document.getElementById('previewImage').src = e.target.result;
    };
    reader.readAsDataURL(file);

    // Show protection options
    protectionOptions.style.display = 'block';
    actionButtons.style.display = 'flex';

    // Clear any previous errors
    hideError();
}

/**
 * Format file size for display
 */
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round((bytes / Math.pow(k, i)) * 100) / 100 + ' ' + sizes[i];
}

/**
 * Handle protect button click
 */
async function handleProtectClick() {
    if (!selectedFile) {
        showError('No file selected');
        return;
    }

    // Validate at least one protection layer is selected
    const hasProtection = faceProtectionCheckbox.checked ||
                         editProtectionCheckbox.checked ||
                         watermarkCheckbox.checked;

    if (!hasProtection) {
        showError('Please select at least one protection layer');
        return;
    }

    // Prepare form data
    const formData = new FormData();
    formData.append('image', selectedFile);
    formData.append('owner_name', ownerNameInput.value || 'DeepSafe User');
    formData.append('face_protection', faceProtectionCheckbox.checked);
    formData.append('edit_protection', editProtectionCheckbox.checked);
    formData.append('watermark', watermarkCheckbox.checked);
    formData.append('watermark_text', watermarkTextInput.value);

    // Hide action buttons and show progress
    actionButtons.style.display = 'none';
    protectionOptions.style.display = 'none';
    progressContainer.style.display = 'block';

    // Disable button
    protectBtn.disabled = true;

    try {
        // Simulate progress
        simulateProgress();

        // Send request
        const response = await fetch('/api/protect', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.success) {
            protectedImageUrl = data.download_url;
            showSuccess(data);
        } else {
            showError(data.error || 'Protection failed');
            // Reset form
            setTimeout(() => {
                resetForm();
            }, 2000);
        }
    } catch (error) {
        console.error('Error:', error);
        showError('An error occurred: ' + error.message);
        resetForm();
    } finally {
        protectBtn.disabled = false;
    }
}

/**
 * Simulate progress bar
 */
function simulateProgress() {
    const progressFill = document.getElementById('progressFill');
    const progressPercent = document.getElementById('progressPercent');
    let progress = 0;

    const interval = setInterval(() => {
        progress += Math.random() * 30;
        if (progress > 90) progress = 90;

        progressFill.style.width = progress + '%';
        progressPercent.textContent = Math.round(progress) + '%';

        if (progress >= 90) {
            clearInterval(interval);
        }
    }, 500);
}

/**
 * Complete progress bar
 */
function completeProgress() {
    const progressFill = document.getElementById('progressFill');
    const progressPercent = document.getElementById('progressPercent');
    progressFill.style.width = '100%';
    progressPercent.textContent = '100%';
}

/**
 * Show success message
 */
function showSuccess(data) {
    completeProgress();

    setTimeout(() => {
        progressContainer.style.display = 'none';
        successMessage.style.display = 'block';

        // Display metadata
        const successDetails = document.getElementById('successDetails');
        let details = '<p><strong>Protection Applied:</strong></p><ul>';

        if (data.metadata) {
            if (data.metadata.face_protection) {
                details += `<li>✓ Anti-Deepfake (${data.metadata.face_protection.faces_detected || 0} faces detected)</li>`;
            }
            if (data.metadata.edit_protection) {
                details += '<li>✓ Anti-Editing Protection</li>';
            }
            if (data.metadata.watermark_protection) {
                details += '<li>✓ Watermark Added</li>';
            }
        }

        details += '</ul>';
        if (data.protection_time) {
            details += `<p><strong>Processing Time:</strong> ${data.protection_time.toFixed(2)}s</p>`;
        }

        successDetails.innerHTML = details;
    }, 2000);
}

/**
 * Show error message
 */
function showError(message) {
    progressContainer.style.display = 'none';
    errorMessage.style.display = 'flex';
    document.getElementById('errorText').textContent = message;
}

/**
 * Hide error message
 */
function hideError() {
    errorMessage.style.display = 'none';
}

/**
 * Download protected image
 */
function downloadProtectedImage() {
    if (protectedImageUrl) {
        window.location.href = protectedImageUrl;
    }
}

/**
 * Reset form to initial state
 */
function resetForm() {
    // Clear file input
    fileInput.value = '';
    selectedFile = null;
    protectedImageUrl = null;

    // Hide all sections
    fileInfo.style.display = 'none';
    protectionOptions.style.display = 'none';
    actionButtons.style.display = 'none';
    progressContainer.style.display = 'none';
    errorMessage.style.display = 'none';
    successMessage.style.display = 'none';

    // Show upload area
    uploadArea.style.display = 'block';
    uploadArea.classList.remove('dragover');

    // Reset progress
    document.getElementById('progressFill').style.width = '0%';
    document.getElementById('progressPercent').textContent = '0%';

    // Reset form fields
    ownerNameInput.value = 'DeepSafe User';
    faceProtectionCheckbox.checked = true;
    editProtectionCheckbox.checked = true;
    watermarkCheckbox.checked = true;
    watermarkTextInput.value = '';

    // Re-check API status
    checkApiStatus();
}

/**
 * Handle keyboard shortcuts
 */
document.addEventListener('keydown', (e) => {
    // Esc to cancel
    if (e.key === 'Escape') {
        if (activeTab === 'protect' && selectedFile) {
            resetForm();
        } else if (activeTab === 'verify' && verifySelectedFile) {
            resetVerifyForm();
        }
    }
});

// =============================================================================
// VERIFICATION TAB FUNCTIONS
// =============================================================================

/**
 * Handle drag over event for verification
 */
function handleVerifyDragOver(e) {
    e.preventDefault();
    e.stopPropagation();
    verifyUploadArea.classList.add('dragover');
}

/**
 * Handle drag leave event for verification
 */
function handleVerifyDragLeave(e) {
    e.preventDefault();
    e.stopPropagation();
    verifyUploadArea.classList.remove('dragover');
}

/**
 * Handle drop event for verification
 */
function handleVerifyDrop(e) {
    e.preventDefault();
    e.stopPropagation();
    verifyUploadArea.classList.remove('dragover');

    const files = e.dataTransfer.files;
    if (files.length > 0) {
        verifyFileInput.files = files;
        handleVerifyFileSelect();
    }
}

/**
 * Handle file selection for verification
 */
function handleVerifyFileSelect() {
    const file = verifyFileInput.files[0];

    if (!file) return;

    // Validate file type
    const allowedTypes = ['image/jpeg', 'image/png', 'image/bmp', 'image/gif', 'image/tiff'];
    if (!allowedTypes.includes(file.type)) {
        alert('File type not supported. Please upload JPG, PNG, BMP, GIF, or TIFF.');
        return;
    }

    // Validate file size (50MB)
    if (file.size > 50 * 1024 * 1024) {
        alert('File too large. Maximum size is 50MB.');
        return;
    }

    verifySelectedFile = file;
    displayVerifyFileInfo(file);
}

/**
 * Display file information for verification
 */
function displayVerifyFileInfo(file) {
    // Hide upload area
    verifyUploadArea.style.display = 'none';

    // Show file info
    verifyFileInfo.style.display = 'flex';
    document.getElementById('verifyFileName').textContent = file.name;
    document.getElementById('verifyFileSize').textContent = formatFileSize(file.size);
    document.getElementById('verifyFileType').textContent = file.type || 'Unknown';

    // Show file preview
    const reader = new FileReader();
    reader.onload = (e) => {
        document.getElementById('verifyPreviewImage').src = e.target.result;
    };
    reader.readAsDataURL(file);

    // Show action buttons
    verifyActionButtons.style.display = 'flex';

    // Hide previous results
    verificationResults.style.display = 'none';
}

/**
 * Handle verify button click
 */
async function handleVerifyClick() {
    if (!verifySelectedFile) {
        alert('No file selected');
        return;
    }

    // Prepare form data
    const formData = new FormData();
    formData.append('image', verifySelectedFile);

    // Hide action buttons and show progress
    verifyActionButtons.style.display = 'none';
    verifyProgressContainer.style.display = 'block';

    // Disable button
    verifyBtn.disabled = true;

    try {
        // Simulate progress
        simulateVerifyProgress();

        // Send request
        const response = await fetch('/api/verify', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.success) {
            displayVerificationResults(data);
        } else {
            alert(data.error || 'Verification failed');
            // Reset form
            setTimeout(() => {
                resetVerifyForm();
            }, 2000);
        }
    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred: ' + error.message);
        resetVerifyForm();
    } finally {
        verifyBtn.disabled = false;
    }
}

/**
 * Simulate progress bar for verification
 */
function simulateVerifyProgress() {
    const progressFill = document.getElementById('verifyProgressFill');
    const progressPercent = document.getElementById('verifyProgressPercent');
    let progress = 0;

    const interval = setInterval(() => {
        progress += Math.random() * 30;
        if (progress > 90) progress = 90;

        progressFill.style.width = progress + '%';
        progressPercent.textContent = Math.round(progress) + '%';

        if (progress >= 90) {
            clearInterval(interval);
        }
    }, 500);
}

/**
 * Complete verification progress bar
 */
function completeVerifyProgress() {
    const progressFill = document.getElementById('verifyProgressFill');
    const progressPercent = document.getElementById('verifyProgressPercent');
    progressFill.style.width = '100%';
    progressPercent.textContent = '100%';
}

/**
 * Display verification results
 */
function displayVerificationResults(data) {
    completeVerifyProgress();

    setTimeout(() => {
        verifyProgressContainer.style.display = 'none';
        verificationResults.style.display = 'block';

        // Overall status
        const isProtected = document.getElementById('isProtected');
        const confidenceScore = document.getElementById('confidenceScore');

        if (data.is_protected) {
            isProtected.textContent = '✅ Yes - Protected';
            isProtected.className = 'positive';
        } else {
            isProtected.textContent = '❌ No - Unprotected';
            isProtected.className = 'negative';
        }

        const confidence = Math.round(data.confidence_score * 100);
        confidenceScore.textContent = confidence + '%';

        // Watermark detection
        displayWatermarkResults(data.watermark_detection);

        // Protection indicators
        displayProtectionIndicators(data.protection_indicators);

        // Quality metrics
        displayQualityMetrics(data.quality_metrics);

        // Manipulation indicators
        displayManipulationIndicators(data.manipulation_indicators);

    }, 1000);
}

/**
 * Display watermark detection results
 */
function displayWatermarkResults(watermark) {
    if (!watermark) return;

    const container = document.getElementById('watermarkDetection');
    container.innerHTML = `
        <div class="detection-item">
            <span class="detection-label">DCT Patterns:</span>
            <span class="detection-value ${watermark.dct_patterns ? 'positive' : 'negative'}">
                ${watermark.dct_patterns ? '✅ Detected' : '❌ Not Detected'}
            </span>
        </div>
        <div class="detection-item">
            <span class="detection-label">LSB Patterns:</span>
            <span class="detection-value ${watermark.lsb_patterns ? 'positive' : 'negative'}">
                ${watermark.lsb_patterns ? '✅ Detected' : '❌ Not Detected'}
            </span>
        </div>
        <div class="detection-item">
            <span class="detection-label">Edge Patterns:</span>
            <span class="detection-value ${watermark.edge_patterns ? 'positive' : 'negative'}">
                ${watermark.edge_patterns ? '✅ Detected' : '❌ Not Detected'}
            </span>
        </div>
        <div class="detection-item">
            <span class="detection-label">Confidence:</span>
            <span class="detection-value">${Math.round(watermark.confidence * 100)}%</span>
        </div>
    `;
}

/**
 * Display protection indicators
 */
function displayProtectionIndicators(protection) {
    if (!protection) return;

    const container = document.getElementById('protectionIndicators');
    container.innerHTML = `
        <div class="indicator-item">
            <span class="indicator-label">Frequency Anomalies:</span>
            <span class="indicator-value ${protection.frequency_anomalies ? 'warning' : 'safe'}">
                ${protection.frequency_anomalies ? '⚠️ Detected' : '✅ Normal'}
            </span>
        </div>
        <div class="indicator-item">
            <span class="indicator-label">Pixel Patterns:</span>
            <span class="indicator-value ${protection.pixel_patterns ? 'warning' : 'safe'}">
                ${protection.pixel_patterns ? '⚠️ Detected' : '✅ Normal'}
            </span>
        </div>
        <div class="indicator-item">
            <span class="indicator-label">Statistical Anomalies:</span>
            <span class="indicator-value ${protection.statistical_anomalies ? 'warning' : 'safe'}">
                ${protection.statistical_anomalies ? '⚠️ Detected' : '✅ Normal'}
            </span>
        </div>
        <div class="indicator-item">
            <span class="indicator-label">Confidence:</span>
            <span class="indicator-value">${Math.round(protection.confidence * 100)}%</span>
        </div>
    `;
}

/**
 * Display quality metrics
 */
function displayQualityMetrics(metrics) {
    if (!metrics) return;

    const container = document.getElementById('qualityMetrics');
    container.innerHTML = `
        <div class="metric-item">
            <span class="metric-label">Noise Level:</span>
            <span class="metric-value">${metrics.noise_level?.toFixed(2) || 'N/A'}</span>
        </div>
        <div class="metric-item">
            <span class="metric-label">Sharpness:</span>
            <span class="metric-value">${metrics.sharpness?.toFixed(2) || 'N/A'}</span>
        </div>
        <div class="metric-item">
            <span class="metric-label">Color Distribution:</span>
            <span class="metric-value">${metrics.color_distribution?.toFixed(2) || 'N/A'}</span>
        </div>
        <div class="metric-item">
            <span class="metric-label">Compression Artifacts:</span>
            <span class="metric-value">${metrics.compression_artifacts || 'N/A'}</span>
        </div>
    `;
}

/**
 * Display manipulation indicators
 */
function displayManipulationIndicators(manipulation) {
    if (!manipulation) return;

    const container = document.getElementById('manipulationIndicators');
    container.innerHTML = `
        <div class="manipulation-item">
            <span class="manipulation-label">ELA Check:</span>
            <span class="manipulation-value ${getManipulationStatusClass(manipulation.ela_check)}">
                ${manipulation.ela_check || 'N/A'}
            </span>
        </div>
        <div class="manipulation-item">
            <span class="manipulation-label">Noise Consistency:</span>
            <span class="manipulation-value ${getManipulationStatusClass(manipulation.noise_consistency)}">
                ${manipulation.noise_consistency || 'N/A'}
            </span>
        </div>
        <div class="manipulation-item">
            <span class="manipulation-label">Confidence:</span>
            <span class="manipulation-value">${Math.round(manipulation.confidence * 100)}%</span>
        </div>
    `;
}

/**
 * Get CSS class for manipulation status
 */
function getManipulationStatusClass(status) {
    if (!status) return '';
    const lower = status.toLowerCase();
    if (lower.includes('safe') || lower.includes('low') || lower.includes('consistent')) {
        return 'safe';
    }
    if (lower.includes('suspicious') || lower.includes('high') || lower.includes('inconsistent')) {
        return 'danger';
    }
    if (lower.includes('possible') || lower.includes('medium')) {
        return 'warning';
    }
    return '';
}

/**
 * Reset verification form
 */
function resetVerifyForm() {
    // Clear file input
    verifyFileInput.value = '';
    verifySelectedFile = null;

    // Hide all sections
    verifyFileInfo.style.display = 'none';
    verifyActionButtons.style.display = 'none';
    verifyProgressContainer.style.display = 'none';
    verificationResults.style.display = 'none';

    // Show upload area
    verifyUploadArea.style.display = 'block';
    verifyUploadArea.classList.remove('dragover');

    // Reset progress
    document.getElementById('verifyProgressFill').style.width = '0%';
    document.getElementById('verifyProgressPercent').textContent = '0%';
}

/**
 * Start application when DOM is ready
 */
document.addEventListener('DOMContentLoaded', init);

/**
 * Update API status periodically
 */
setInterval(checkApiStatus, 30000); // Check every 30 seconds
