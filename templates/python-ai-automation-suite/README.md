# Python AI Automation Suite

A comprehensive collection of automation tools for common tasks including RSS ingestion, video processing, text-to-speech, screenshot capture, and PDF summarization.

## Features

- **RSS Ingestion**: Fetch and parse RSS feeds from any source
- **Video Concatenation**: Merge multiple videos using FFmpeg
- **Text-to-Speech**: Convert text to speech (dummy/extensible)
- **Screenshot Automation**: Capture website screenshots
- **PDF Summarization**: Extract and summarize PDF content
- **CLI Interface**: Easy-to-use command-line interface
- **Modular Architecture**: Each tool is independent and reusable
- **Batch Processing**: Process multiple files at once

## Installation

### Basic Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### System Dependencies

**Video Processing (FFmpeg):**
```bash
# Ubuntu/Debian
sudo apt-get install ffmpeg

# macOS
brew install ffmpeg

# Windows
# Download from https://ffmpeg.org/download.html
```

**Screenshot Capture (Chrome):**
```bash
# Ubuntu/Debian
sudo apt-get install chromium-browser

# macOS
brew install --cask google-chrome

# Windows
# Download Chrome from https://www.google.com/chrome/
```

### Optional Dependencies

```bash
# For real TTS (instead of dummy)
pip install pyttsx3  # Offline TTS
pip install gTTS  # Google Translate TTS

# For better PDF extraction
pip install pdfplumber

# For advanced screenshot capture
pip install selenium webdriver-manager
```

## Usage

### Command Line Interface

The main CLI provides access to all tools:

```bash
python cli.py --help
```

### RSS Ingestion

```bash
# Fetch RSS feed
python cli.py rss --url https://hnrss.org/frontpage --output feeds.json --limit 10

# Example output: output/rss_feed.json
```

### Video Concatenation

```bash
# Concatenate videos
python cli.py video --input video1.mp4 video2.mp4 video3.mp4 --output final.mp4

# Example with format
python cli.py video --input *.mp4 --output merged.mp4 --format mp4
```

### Text-to-Speech

```bash
# Generate speech from text
python cli.py tts --text "Hello, this is a test" --output speech.mp3

# Generate from file
python cli.py tts --file input.txt --output speech.mp3 --voice default
```

### Screenshot Capture

```bash
# Capture website screenshot
python cli.py screenshot --url https://example.com --output screenshot.png

# Custom dimensions
python cli.py screenshot --url https://example.com --output screenshot.png --width 1920 --height 1080 --delay 3
```

### PDF Summarization

```bash
# Summarize PDF
python cli.py pdf --input document.pdf --output summary.txt

# With custom length
python cli.py pdf --input document.pdf --output summary.txt --max-length 300
```

## Python API

You can also use the modules directly in your Python code:

### RSS Example

```python
from src.rss.ingestion import RSSIngester

ingester = RSSIngester()
items = ingester.fetch('https://hnrss.org/frontpage', limit=10)

# Filter by keyword
python_items = ingester.filter_by_keyword(items, 'python')

# Save to file
ingester.save(items, 'feeds.json')
```

### Video Example

```python
from src.video.concat import VideoConcat

concat = VideoConcat()
concat.concatenate(
    ['video1.mp4', 'video2.mp4'],
    'output.mp4'
)
```

### TTS Example

```python
from src.tts.generator import TTSGenerator

tts = TTSGenerator()
tts.generate(
    "Hello world",
    'speech.mp3',
    voice='default'
)
```

### Screenshot Example

```python
from src.screenshot.capture import ScreenshotCapture

capture = ScreenshotCapture()
capture.capture(
    'https://example.com',
    'screenshot.png',
    width=1920,
    height=1080
)
```

### PDF Example

```python
from src.pdf.summarizer import PDFSummarizer

summarizer = PDFSummarizer()
summary = summarizer.summarize('document.pdf', max_length=500)
summarizer.save(summary, 'summary.txt')
```

## Examples

See the `examples/` directory for complete examples:

- `rss_example.py` - RSS feed ingestion
- `video_example.py` - Video concatenation
- `automation_pipeline.py` - Complete automation pipeline

Run examples:

```bash
python examples/rss_example.py
python examples/automation_pipeline.py
```

## Project Structure

```
python-ai-automation-suite/
├── cli.py                    # Main CLI entry point
├── src/
│   ├── rss/
│   │   └── ingestion.py      # RSS ingestion module
│   ├── video/
│   │   └── concat.py         # Video concatenation
│   ├── tts/
│   │   └── generator.py      # Text-to-speech (dummy)
│   ├── screenshot/
│   │   └── capture.py        # Screenshot automation
│   └── pdf/
│       └── summarizer.py     # PDF summarization
├── examples/                 # Usage examples
├── tests/                    # Unit tests
├── output/                   # Output directory
├── requirements.txt          # Dependencies
└── Dockerfile               # Docker configuration
```

## Testing

```bash
# Run all tests
python -m pytest tests/

# Run specific test
python -m pytest tests/test_rss.py

# Run with coverage
python -m pytest --cov=src tests/
```

## Docker

```bash
# Build image
docker build -t ai-automation-suite .

# Run commands
docker run ai-automation-suite rss --url https://hnrss.org/frontpage --output /output/feed.json

# Interactive mode
docker run -it -v $(pwd)/output:/app/output ai-automation-suite
```

## Configuration

Environment variables:

- `OUTPUT_DIR` - Default output directory (default: `output/`)
- `TTS_ENGINE` - TTS engine to use (default: `dummy`)
- `CHROME_PATH` - Path to Chrome/Chromium binary

## Extending the Suite

### Adding a New Module

1. Create new directory in `src/`
2. Implement your module
3. Add to `cli.py`:

```python
# In cli.py
from src.newmodule.tool import NewTool

# Add subparser
new_parser = subparsers.add_parser('newtool', help='Description')
# Add arguments...

# Add handler
elif args.command == 'newtool':
    tool = NewTool()
    tool.run(args)
```

### Integrating Real AI Services

The current implementation uses dummy modules for TTS and summarization. To integrate real AI services:

**For TTS:**
- Replace dummy implementation with gTTS, pyttsx3, or cloud APIs (Google, AWS Polly)

**For PDF Summarization:**
- Integrate OpenAI API, Anthropic Claude, or Hugging Face transformers

**For Advanced Features:**
- Add OCR with Tesseract
- Add image analysis with OpenAI Vision or Google Cloud Vision
- Add document classification with transformers

## Production Considerations

1. **Error Handling**: Add robust error handling and logging
2. **Rate Limiting**: Implement rate limiting for API calls
3. **Caching**: Cache results to reduce redundant processing
4. **Async Processing**: Use asyncio for concurrent operations
5. **Configuration**: Use config files or environment variables
6. **Monitoring**: Add metrics and monitoring
7. **Security**: Sanitize inputs, validate URLs, scan files

## Requirements

- Python 3.8+
- FFmpeg (for video processing)
- Chrome/Chromium (for screenshots)
- Internet connection (for RSS feeds, screenshots)

## License

MIT License - feel free to use this template for your projects.

## Screenshots

See the `/screenshots` folder for application screenshots.
