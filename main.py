# ------------------- EL PYTHONCITO XD 🐍🐍🐍🐍
import spotipy
import os
from spotipy.oauth2 import SpotifyOAuth
from scraping import getSongsList
from dotenv import load_dotenv

# CARGAR VARIABLES DE ENTORNO
load_dotenv()

# CONFIGURACIÓN
CLIEND_ID = os.getenv("SPOTIPY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIPY_CLIENT_SECRET")
REDIRECT_URI = os.getenv("SPOTIPY_REDIRECT_URI")
PLAYLIST_ID = os.getenv("SPOTIPY_PLAYLIST_ID")

if os.path.exists(".cache-pythoncito"):
    os.remove(".cache-pythoncito")

scope = "playlist-modify-private playlist-modify-public"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=CLIEND_ID.strip(),
    client_secret=CLIENT_SECRET.strip(),
    redirect_uri=REDIRECT_URI,
    scope=scope,
    cache_path=".cache-pythoncito",
    show_dialog=True,
))

try:
    user = sp.current_user()
    print(f"🐍 ¡Conectado como: {user['display_name']}!")

    # Scraping Billboard
    song_list = getSongsList()

    # Añadir canciones
    counter = 1
    for song in song_list:
        busqueda = sp.search(q=song, type='track', limit=1)
        track_uri = busqueda['tracks']['items'][0]['uri']
        sp.playlist_add_items(playlist_id=PLAYLIST_ID, items=[track_uri])
        print(f"🚀 Canción añadida correctamente: {counter}. {song}")
        counter += 1

except Exception as e:
    print(f"❌ Error: {e}")

print("Finished")
