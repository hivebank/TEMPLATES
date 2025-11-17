#!/usr/bin/env python3
"""
AI Automation Suite - Command Line Interface
Main entry point for all automation tools
"""

import argparse
import sys
from src.rss.ingestion import RSSIngester
from src.video.concat import VideoConcat
from src.tts.generator import TTSGenerator
from src.screenshot.capture import ScreenshotCapture
from src.pdf.summarizer import PDFSummarizer


def main():
    parser = argparse.ArgumentParser(
        description='AI Automation Suite - Various automation tools',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s rss --url https://example.com/feed.xml --output feeds.json
  %(prog)s video --input video1.mp4 video2.mp4 --output final.mp4
  %(prog)s tts --text "Hello world" --output speech.mp3
  %(prog)s screenshot --url https://example.com --output screenshot.png
  %(prog)s pdf --input document.pdf --output summary.txt
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # RSS command
    rss_parser = subparsers.add_parser('rss', help='Ingest RSS feeds')
    rss_parser.add_argument('--url', required=True, help='RSS feed URL')
    rss_parser.add_argument('--output', default='output/rss_feed.json', help='Output file path')
    rss_parser.add_argument('--limit', type=int, default=10, help='Maximum items to fetch')

    # Video command
    video_parser = subparsers.add_parser('video', help='Concatenate video files')
    video_parser.add_argument('--input', nargs='+', required=True, help='Input video files')
    video_parser.add_argument('--output', default='output/concatenated.mp4', help='Output video file')
    video_parser.add_argument('--format', default='mp4', help='Output format')

    # TTS command
    tts_parser = subparsers.add_parser('tts', help='Generate text-to-speech')
    tts_parser.add_argument('--text', help='Text to convert to speech')
    tts_parser.add_argument('--file', help='Text file to convert')
    tts_parser.add_argument('--output', default='output/speech.mp3', help='Output audio file')
    tts_parser.add_argument('--voice', default='default', help='Voice to use')

    # Screenshot command
    screenshot_parser = subparsers.add_parser('screenshot', help='Capture website screenshots')
    screenshot_parser.add_argument('--url', required=True, help='URL to screenshot')
    screenshot_parser.add_argument('--output', default='output/screenshot.png', help='Output image file')
    screenshot_parser.add_argument('--width', type=int, default=1920, help='Screenshot width')
    screenshot_parser.add_argument('--height', type=int, default=1080, help='Screenshot height')
    screenshot_parser.add_argument('--delay', type=int, default=2, help='Delay before capture (seconds)')

    # PDF command
    pdf_parser = subparsers.add_parser('pdf', help='Summarize PDF documents')
    pdf_parser.add_argument('--input', required=True, help='Input PDF file')
    pdf_parser.add_argument('--output', default='output/summary.txt', help='Output summary file')
    pdf_parser.add_argument('--max-length', type=int, default=500, help='Maximum summary length')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    try:
        if args.command == 'rss':
            ingester = RSSIngester()
            result = ingester.fetch(args.url, limit=args.limit)
            ingester.save(result, args.output)
            print(f"✓ RSS feed saved to {args.output}")

        elif args.command == 'video':
            concat = VideoConcat()
            concat.concatenate(args.input, args.output, format=args.format)
            print(f"✓ Videos concatenated to {args.output}")

        elif args.command == 'tts':
            generator = TTSGenerator()
            if args.text:
                text = args.text
            elif args.file:
                with open(args.file, 'r') as f:
                    text = f.read()
            else:
                print("Error: Either --text or --file must be provided")
                return
            generator.generate(text, args.output, voice=args.voice)
            print(f"✓ Speech generated to {args.output}")

        elif args.command == 'screenshot':
            capture = ScreenshotCapture()
            capture.capture(args.url, args.output, width=args.width, height=args.height, delay=args.delay)
            print(f"✓ Screenshot saved to {args.output}")

        elif args.command == 'pdf':
            summarizer = PDFSummarizer()
            summary = summarizer.summarize(args.input, max_length=args.max_length)
            summarizer.save(summary, args.output)
            print(f"✓ Summary saved to {args.output}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
