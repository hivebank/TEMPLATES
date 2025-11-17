"""Screenshot Capture Module"""

import subprocess
import os
import time


class ScreenshotCapture:
    """
    Capture website screenshots
    Requires: Chrome/Chromium browser
    """

    def capture(self, url: str, output_path: str, width: int = 1920, height: int = 1080, delay: int = 2):
        """
        Capture screenshot of a website

        Args:
            url: URL to capture
            output_path: Output image file path
            width: Screenshot width in pixels
            height: Screenshot height in pixels
            delay: Delay before capture in seconds
        """
        print(f"Capturing screenshot of {url}...")

        # Create output directory
        os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)

        # Try different methods
        try:
            self._capture_with_chrome(url, output_path, width, height, delay)
        except Exception as e:
            print(f"Chrome capture failed: {e}")
            try:
                self._capture_with_webkit2png(url, output_path, width, height)
            except Exception as e2:
                print(f"webkit2png capture failed: {e2}")
                # Fallback to placeholder
                self._create_placeholder(url, output_path, width, height)

    def _capture_with_chrome(self, url: str, output_path: str, width: int, height: int, delay: int):
        """Capture using headless Chrome"""
        cmd = [
            'google-chrome',  # or 'chromium-browser' or 'chrome'
            '--headless',
            '--disable-gpu',
            f'--window-size={width},{height}',
            '--screenshot=' + output_path,
            url
        ]

        # Try alternate Chrome commands
        for chrome_cmd in ['google-chrome', 'chromium-browser', 'chrome', 'google-chrome-stable']:
            try:
                cmd[0] = chrome_cmd
                time.sleep(delay)
                subprocess.run(cmd, check=True, capture_output=True, timeout=30)
                print(f"Screenshot captured successfully")
                return
            except (subprocess.CalledProcessError, FileNotFoundError):
                continue

        raise RuntimeError("Chrome/Chromium not found")

    def _capture_with_webkit2png(self, url: str, output_path: str, width: int, height: int):
        """Capture using webkit2png (macOS)"""
        cmd = [
            'webkit2png',
            '-F',  # Full page
            '-o', output_path.replace('.png', ''),
            url
        ]
        subprocess.run(cmd, check=True, capture_output=True)

    def _create_placeholder(self, url: str, output_path: str, width: int, height: int):
        """Create a placeholder image with PIL"""
        try:
            from PIL import Image, ImageDraw, ImageFont
        except ImportError:
            # Create text placeholder
            with open(output_path.replace('.png', '.txt'), 'w') as f:
                f.write(f"[Screenshot Placeholder]\n")
                f.write(f"URL: {url}\n")
                f.write(f"Size: {width}x{height}\n")
                f.write(f"\nTo enable screenshots, install:\n")
                f.write(f"1. Chrome/Chromium browser\n")
                f.write(f"2. Or: pip install Pillow selenium webdriver-manager\n")
            print(f"Created text placeholder at {output_path.replace('.png', '.txt')}")
            return

        # Create placeholder image
        img = Image.new('RGB', (width, height), color='white')
        draw = ImageDraw.Draw(img)

        text = f"Screenshot Placeholder\n{url}"
        draw.text((50, 50), text, fill='black')

        img.save(output_path)
        print(f"Created placeholder screenshot")

    def batch_capture(self, urls: list, output_dir: str, **kwargs):
        """Capture multiple URLs"""
        os.makedirs(output_dir, exist_ok=True)

        for i, url in enumerate(urls):
            output_path = os.path.join(output_dir, f"screenshot_{i+1}.png")
            try:
                self.capture(url, output_path, **kwargs)
            except Exception as e:
                print(f"Failed to capture {url}: {e}")
