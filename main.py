import yt_dlp
import os

def download_playlist_audio(playlist_url, base_output_folder="Music_Downloads"):
    """
    Downloads all videos in a YouTube playlist and converts them to MP3.
    """
    # Create the base folder if it doesn't exist
    if not os.path.exists(base_output_folder):
        os.makedirs(base_output_folder)

    # Configuration options for yt-dlp
    ydl_opts = {
        'format': 'bestaudio/best',  # Grab the best audio quality available
        'ignoreerrors': True,        # Skip private/deleted videos without crashing the whole script
        'outtmpl': f'{base_output_folder}/%(playlist)s/%(title)s.%(ext)s', # Auto-organize into folders by playlist name
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',   # Convert to mp3
            'preferredquality': '192', # 192kbps is a good balance of quality and file size
        }],
    }

    print(f"Connecting to playlist: {playlist_url}")
    print("This might take a moment to fetch the video list...\n")
    
    # Execute the download
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([playlist_url])
        print("\n✅ Playlist download complete!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")

# --- Run the Script ---
if __name__ == "__main__":
    print("🎵 YouTube Playlist to MP3 Downloader 🎵")
    url = input("Paste the YouTube Playlist URL here: ").strip()
    
    if url:
        download_playlist_audio(url)
    else:
        print("No URL provided. Exiting.")