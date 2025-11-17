#!/usr/bin/env python3
"""Example: Video Concatenation"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.video.concat import VideoConcat


def main():
    print("Video Concatenation Example")
    print("=" * 80)

    # Note: This example assumes you have video files
    # For testing, you can create sample videos with:
    # ffmpeg -f lavfi -i testsrc=duration=10:size=1280x720:rate=30 video1.mp4
    # ffmpeg -f lavfi -i testsrc=duration=10:size=1280x720:rate=30 video2.mp4

    concat = VideoConcat()

    # Example video files
    input_files = [
        'examples/sample_video1.mp4',
        'examples/sample_video2.mp4',
    ]

    output_file = 'output/concatenated_video.mp4'

    print(f"\nInput files: {input_files}")
    print(f"Output file: {output_file}")

    # Check if input files exist
    missing = [f for f in input_files if not os.path.exists(f)]
    if missing:
        print(f"\nWarning: Missing input files: {missing}")
        print("Create sample videos with:")
        print("  ffmpeg -f lavfi -i testsrc=duration=10:size=1280x720:rate=30 examples/sample_video1.mp4")
        print("  ffmpeg -f lavfi -i testsrc=duration=10:size=1280x720:rate=30 examples/sample_video2.mp4")
        return

    try:
        concat.concatenate(input_files, output_file)
        print(f"\n✓ Videos concatenated successfully!")
        print(f"  Output: {output_file}")
    except Exception as e:
        print(f"\nError: {e}")


if __name__ == '__main__':
    main()
