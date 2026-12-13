import yt_dlp


def descargar_mp4_sin_audio(url_youtube, nombre_salida="video_sin_audio"):
    opciones = {
        # Prioriza video en formato MP4 (H.264/AVC) sin pista de audio;
        # si no está disponible, toma el mejor video disponible sin audio
        "format": "bestvideo[ext=mp4]/bestvideo",
        "merge_output_format": "mp4",
        "outtmpl": f"{nombre_salida}.%(ext)s",
    }

    print(f"Descargando video sin audio de: {url_youtube}...")
    with yt_dlp.YoutubeDL(opciones) as ydl:
        ydl.download([url_youtube])
    print(f"¡Listo! Archivo guardado como {nombre_salida}.mp4")


if __name__ == "__main__":
    url = "https://www.youtube.com/shorts/mZx1oqk6fRY"
    descargar_mp4_sin_audio(url, "video_sin_audio")