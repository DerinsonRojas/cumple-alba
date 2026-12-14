import yt_dlp


def descargar_audio_mp3(url_youtube, nombre_salida="audio_descargado", bitrate="192"):
    opciones = {
        # Descarga la mejor pista de audio disponible
        "format": "bestaudio/best",
        # Extrae y convierte el audio a MP3 usando ffmpeg
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": bitrate,
            }
        ],
        "outtmpl": f"{nombre_salida}.%(ext)s",
    }

    print(f"Descargando audio de: {url_youtube}...")
    with yt_dlp.YoutubeDL(opciones) as ydl:
        ydl.download([url_youtube])
    print(f"¡Listo! Archivo guardado como {nombre_salida}.mp3")


if __name__ == "__main__":
    url = "https://www.youtube.com/watch?v=jWQx2f-CErU"
    descargar_audio_mp3(url, "audio_descargado")