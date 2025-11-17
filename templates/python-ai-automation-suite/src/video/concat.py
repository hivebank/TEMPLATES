"""Video Concatenation Module using FFmpeg"""

import subprocess
import os
from typing import List


class VideoConcat:
    """Concatenate multiple video files using FFmpeg"""

    def __init__(self):
        self.check_ffmpeg()

    def check_ffmpeg(self):
        """Check if ffmpeg is installed"""
        try:
            subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True)
        except (subprocess.CalledProcessError, FileNotFoundError):
            raise RuntimeError(
                "FFmpeg not found. Please install FFmpeg:\n"
                "  Ubuntu/Debian: sudo apt-get install ffmpeg\n"
                "  macOS: brew install ffmpeg\n"
                "  Windows: Download from https://ffmpeg.org/download.html"
            )

    def concatenate(self, input_files: List[str], output_file: str, format: str = 'mp4'):
        """
        Concatenate video files

        Args:
            input_files: List of input video file paths
            output_file: Output file path
            format: Output format (default: mp4)
        """
        # Validate input files
        for file in input_files:
            if not os.path.exists(file):
                raise FileNotFoundError(f"Input file not found: {file}")

        print(f"Concatenating {len(input_files)} video files...")

        # Create temporary file list for FFmpeg
        filelist_path = 'output/filelist.txt'
        os.makedirs('output', exist_ok=True)

        with open(filelist_path, 'w') as f:
            for file in input_files:
                f.write(f"file '{os.path.abspath(file)}'\n")

        try:
            # Run FFmpeg concat
            cmd = [
                'ffmpeg',
                '-f', 'concat',
                '-safe', '0',
                '-i', filelist_path,
                '-c', 'copy',
                output_file,
                '-y'  # Overwrite output file
            ]

            result = subprocess.run(cmd, capture_output=True, text=True)

            if result.returncode != 0:
                raise RuntimeError(f"FFmpeg error: {result.stderr}")

            print(f"Videos concatenated successfully")

        finally:
            # Cleanup
            if os.path.exists(filelist_path):
                os.remove(filelist_path)

    def get_video_info(self, video_path: str) -> dict:
        """Get video information using FFprobe"""
        cmd = [
            'ffprobe',
            '-v', 'quiet',
            '-print_format', 'json',
            '-show_format',
            '-show_streams',
            video_path
        ]

        result = subprocess.run(cmd, capture_output=True, text=True)
        import json
        return json.loads(result.stdout)
