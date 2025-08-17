from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import openai
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create uploads directory
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Configure OpenAI (you'll need to set your API key)
# openai.api_key = os.getenv('OPENAI_API_KEY')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and file.filename.endswith('.txt'):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Read file content
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        return jsonify({'content': content, 'filename': filename})
    
    return jsonify({'error': 'Invalid file type. Please upload a .txt file'}), 400

@app.route('/summarize', methods=['POST'])
def summarize():
    data = request.json
    transcript = data.get('transcript', '')
    custom_prompt = data.get('prompt', 'Summarize this meeting transcript')
    
    # Simple summarization (replace with actual AI service)
    # For demo purposes, using a basic summary
    summary = f"Summary based on prompt: '{custom_prompt}'\n\n"
    summary += "Key Points:\n"
    
    # Basic keyword extraction for demo
    lines = transcript.split('\n')[:10]  # First 10 lines
    for i, line in enumerate(lines, 1):
        if line.strip():
            summary += f"{i}. {line.strip()[:100]}...\n"
    
    # Uncomment below for actual OpenAI integration
  
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": custom_prompt},
                {"role": "user", "content": transcript}
            ],
            max_tokens=500
        )
        summary = response.choices[0].message.content
    except Exception as e:
        return jsonify({'error': f'AI service error: {str(e)}'}), 500

    
    return jsonify({'summary': summary})

@app.route('/send_email', methods=['POST'])
def send_email():
    data = request.json
    recipients = data.get('recipients', [])
    summary = data.get('summary', '')
    subject = data.get('subject', 'Meeting Summary')
    
    # Email configuration
    smtp_server = "smtp.gmail.com"
    smtp_port = 587
    sender_email = os.getenv('SENDER_EMAIL', 'your-email@gmail.com')
    sender_password = os.getenv('SENDER_PASSWORD', 'your-app-password')
    
    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['Subject'] = subject
        msg.attach(MIMEText(summary, 'plain'))
        
        # Send email
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, sender_password)
        
        for recipient in recipients:
            msg['To'] = recipient
            server.send_message(msg)
            del msg['To']
        
        server.quit()
        return jsonify({'message': 'Emails sent successfully'})
        
    except Exception as e:
        return jsonify({'error': f'Email sending failed: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True)