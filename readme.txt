# Movie Namer

Movie Namer is a Python script designed to help users rename movie files for better compatibility with Jellyfin and other media servers. When movies are downloaded, their filenames often contain extra information (such as resolution, encoding, release group, etc.) that can make it difficult for Jellyfin to automatically match them with the correct metadata. This script cleans up movie filenames, leaving only the movie name and its release year in parentheses (e.g., "Inception (2010).mkv").

## Features
- Automatically renames movie files in a specified directory
- Removes unnecessary information from filenames
- Keeps only the movie name and year
- Supports common video file extensions
- Easy to customize for different naming conventions

## How to Use
1. Place the script in the folder containing your movie files, or specify the path to your movie directory in the script.
2. Edit the script if you need to change supported file extensions or adjust the renaming pattern.
3. Run the script using Python 3:
   ```powershell
   python MovieNamer.py
   ```
4. The script will rename all movie files in the directory to the format: `Moviename (Year).ext`

## Notes
- Make sure to back up your files before running the script.
- The script uses regular expressions to extract the movie name and year. If your filenames use a very different format, you may need to adjust the regex pattern in the script.
- The script is open source and can be edited to fit your needs.

## Example
Original filename:
```
Inception.2010.1080p.BluRay.x264.YIFY.mkv
```
Renamed to:
```
Inception (2010).mkv
```

## License
This project is open source. Feel free to modify and share!
