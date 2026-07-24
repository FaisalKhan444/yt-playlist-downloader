from pathlib import Path
from yt_dlp import YoutubeDL

# ======================================================
# YouTube Playlist URL
# ======================================================
PLAYLIST_URL = (
    "https://youtube.com/playlist?list=PLKnIA16_RmvYuZauWaPlRTC54KxSNLtNn&si=iN8o10CPtoVZH4OTs"
)

# ======================================================
# Output Directory
# ======================================================
DOWNLOAD_DIR = Path("Downloads")
DOWNLOAD_DIR.mkdir(exist_ok=True)


# ======================================================
# Progress Display
# ======================================================
def progress_hook(d):
    status = d.get("status")

    if status == "downloading":
        percent = d.get("_percent_str", "").strip()
        speed = d.get("_speed_str", "N/A")
        eta = d.get("_eta_str", "N/A")

        print(
            f"\rDownloading: {percent:<8} | Speed: {speed:<12} | ETA: {eta:<8}",
            end="",
            flush=True,
        )

    elif status == "finished":
        print("\n✓ Download complete. Merging audio and video...")


# ======================================================
# yt-dlp Options
# ======================================================
ydl_opts = {
    # Best MP4 video (up to 720p) + best M4A audio
    "format": (
        "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/"
        "bestvideo[height<=720]+bestaudio/"
        "best[height<=720]"
    ),

    # Output filename
    "outtmpl": str(
        DOWNLOAD_DIR / "%(playlist_index)03d - %(title)s.%(ext)s"
    ),

    # Merge into MP4
    "merge_output_format": "mp4",

    # Resume interrupted downloads
    "continuedl": True,

    # Skip videos already downloaded
    "download_archive": str(DOWNLOAD_DIR / "downloaded.txt"),

    # Continue playlist even if one video fails
    "ignoreerrors": True,

    # Retry settings
    "retries": 20,
    "fragment_retries": 20,
    "extractor_retries": 20,

    # Network timeout (seconds)
    "socket_timeout": 30,

    # Pause before retries
    "sleep_interval": 2,
    "max_sleep_interval": 10,

    # Download fragments in parallel
    "concurrent_fragment_downloads": 4,

    # Playlist
    "noplaylist": False,

    # Progress callback
    "progress_hooks": [progress_hook],

    # Console output
    "quiet": False,
    "no_warnings": True,
}


# ======================================================
# Main
# ======================================================
def main():
    print("=" * 60)
    print("Starting playlist download...")
    print("=" * 60)

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([PLAYLIST_URL])

    print("\n" + "=" * 60)
    print("All downloads finished!")
    print("=" * 60)


if __name__ == "__main__":
    main()