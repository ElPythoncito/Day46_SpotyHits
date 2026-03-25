# ---------------- EL PYTHONCITO XD 🐍!!!!
from bs4 import BeautifulSoup
import requests

# SONGS LIST
songs_list_cleaned1 = []
songs_list_cleaned2 = []
numberSongs = 100

url = "https://www.billboard.com/charts/year-end/2025/billboard-global-200/"


def getSongsList():
    # Solicitud HTTPS 🌐
    response = requests.get(url=url)
    billboard_response = response.text

    # Objeto BS4
    soup = BeautifulSoup(billboard_response, "html.parser")

    # Obtener canciones 🎵
    songs = soup.select(selector=".o-chart-results-list-row-container #title-of-a-story")

    # Limpieza número 1 (Remover los espacios iniciales). Limitamos la lista a 100 canciones
    counter1 = 1
    for song in songs:
        if counter1 <= numberSongs:
            currentSong = song.text.split("\n\n\t\n\t\n\t\t\n\t\t\t\t\t")[1]
            songs_list_cleaned1.append(currentSong)
            counter1 += 1

    # Limpieza número 2 (Remover los espacios del final)}
    for song in songs_list_cleaned1:
        currentSong = song.split("\t\t\n\t\n")[0]
        songs_list_cleaned2.append(currentSong)

    return songs_list_cleaned2

getSongsList()

"""
\n\n\t\n\t\n\t\t\n\t\t\t\t\t       \t\t\n\t\n 
"""
