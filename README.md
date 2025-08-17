# Meeting Summary Generator

A full-stack web application for generating and sharing meeting summaries from transcript files.

## Features

1. **File Upload**: Upload text transcript files (.txt format)
2. **Custom Prompts**: Enter custom prompts to guide summary generation
3. **Editable Summaries**: Generated summaries are fully editable
4. **Email Sharing**: Share summaries via email to multiple recipients

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set environment variables (optional for AI integration):
```bash
set OPENAI_API_KEY=your_openai_api_key
set SENDER_EMAIL=your_email@gmail.com
set SENDER_PASSWORD=your_app_password
```

3. Run the application:
```bash
python app.py
```

4. Open http://localhost:5000 in your browser

## Usage

1. Upload a meeting transcript (.txt file)
2. Enter a custom prompt for summarization
3. Click "Generate Summary" to create the summary
4. Edit the summary as needed
5. Enter recipient email addresses and send
