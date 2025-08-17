let transcriptContent = '';

function uploadFile() {
    const fileInput = document.getElementById('fileInput');
    const file = fileInput.files[0];
    
    if (!file) {
        showStatus('uploadStatus', 'Please select a file', 'error');
        return;
    }
    
    const formData = new FormData();
    formData.append('file', file);
    
    fetch('/upload', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            showStatus('uploadStatus', data.error, 'error');
        } else {
            transcriptContent = data.content;
            showStatus('uploadStatus', `File uploaded successfully: ${data.filename}`, 'success');
        }
    })
    .catch(error => {
        showStatus('uploadStatus', 'Upload failed: ' + error.message, 'error');
    });
}

function generateSummary() {
    if (!transcriptContent) {
        showStatus('uploadStatus', 'Please upload a transcript file first', 'error');
        return;
    }
    
    const customPrompt = document.getElementById('customPrompt').value;
    
    fetch('/summarize', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            transcript: transcriptContent,
            prompt: customPrompt
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            showStatus('uploadStatus', data.error, 'error');
        } else {
            document.getElementById('summaryText').value = data.summary;
            showStatus('uploadStatus', 'Summary generated successfully', 'success');
        }
    })
    .catch(error => {
        showStatus('uploadStatus', 'Summary generation failed: ' + error.message, 'error');
    });
}

function sendEmail() {
    const summary = document.getElementById('summaryText').value;
    const subject = document.getElementById('emailSubject').value;
    const recipientsText = document.getElementById('emailRecipients').value;
    
    if (!summary) {
        showStatus('emailStatus', 'Please generate a summary first', 'error');
        return;
    }
    
    if (!recipientsText) {
        showStatus('emailStatus', 'Please enter recipient email addresses', 'error');
        return;
    }
    
    const recipients = recipientsText.split('\n').filter(email => email.trim());
    
    fetch('/send_email', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            recipients: recipients,
            summary: summary,
            subject: subject
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            showStatus('emailStatus', data.error, 'error');
        } else {
            showStatus('emailStatus', data.message, 'success');
        }
    })
    .catch(error => {
        showStatus('emailStatus', 'Email sending failed: ' + error.message, 'error');
    });
}

function showStatus(elementId, message, type) {
    const statusElement = document.getElementById(elementId);
    statusElement.textContent = message;
    statusElement.className = type;
}