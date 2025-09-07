"""
Movie Namer - Rename movie files for Jellyfin compatibility

This script scans a directory for movie files and renames them to the format:
    Moviename (Year).ext

Extra info (resolution, release group, etc.) is removed to help Jellyfin match metadata.

Edit the MOVIE_DIR variable below to set your movie folder.
"""
import os
import re

# Edit this to your movie folder path, or leave as '.' to use the current folder
MOVIE_DIR = '.'

# Supported video file extensions
VIDEO_EXTENSIONS = ['.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv']

# Regex pattern to extract movie name and year
# Example matches: "Inception.2010.1080p.BluRay.x264.YIFY.mkv" -> "Inception", "2010"
PATTERN = re.compile(r'^(?P<name>.+?)[ ._\-]+(?P<year>\d{4})[ ._\-].*?(?P<ext>\.[a-zA-Z0-9]+)$')

for filename in os.listdir(MOVIE_DIR):
    filepath = os.path.join(MOVIE_DIR, filename)
    if not os.path.isfile(filepath):
        continue
    ext = os.path.splitext(filename)[1].lower()
    if ext not in VIDEO_EXTENSIONS:
        continue
    match = PATTERN.match(filename)
    if match:
        name = match.group('name').replace('.', ' ').replace('_', ' ').replace('-', ' ').strip()
        year = match.group('year')
        new_filename = f"{name} ({year}){ext}"
        new_filepath = os.path.join(MOVIE_DIR, new_filename)
        if new_filename != filename:
            print(f"Renaming: {filename} -> {new_filename}")
            os.rename(filepath, new_filepath)
    else:
        print(f"Skipped (pattern not matched): {filename}")

# End of script
# You can customize VIDEO_EXTENSIONS or PATTERN for your needs.
