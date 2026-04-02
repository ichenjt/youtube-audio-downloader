import yt_dlp

def download_audio(url):
    try:
        with yt_dlp.YoutubeDL() as ydl:
            ydl.download([url])
    except Exception as e:
        print("Download failed:", e)

if __name__ == "__main__":
    url = input("Enter YouTube URL: ")
    download_audio(url)