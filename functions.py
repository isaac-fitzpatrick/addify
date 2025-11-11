import spotipy
import time
from spotipy.oauth2 import SpotifyOAuth

class AutoAdd():
    def __init__(self):
        pass

    def context():
        auth = Authentication()
        sp = auth.user_lib()
        playback = sp.current_playback(market=None, additional_types=None)
        if not playback or not playback.get('item'):
            print("⚠️ No track currently playing.")
            return None, None, None, None
        track_uri = playback['item']['uri']
        track_id = playback['item']['id']
        progress_ms = playback.get('progress_ms', 0)
        context_uri = playback.get('context', {}).get('uri')
        return track_id, track_uri, context_uri, progress_ms, sp

    def track_in_playlist(sp, playlist_id, track_id):
        results = sp.playlist_items(playlist_id, fields='items.track.id,total', additional_types=['track'])
        tracks = results['items']
        for item in tracks:
            if item['track']['id'] == track_id:
                return True
        return False
    
    def add_to_playlist():
        track_id, track_uri, context_uri, progress_ms, sp = AutoAdd.context()
        if context_uri and 'playlist' in context_uri and progress_ms > 6000:
            playlist_id = context_uri.split(':')[-1]
            in_playlist = AutoAdd.track_in_playlist(sp, playlist_id, track_id)
            if in_playlist:
                print("✅ Track is already in the playlist.")
            else:
                sp.playlist_add_items(playlist_id, [track_uri])
                print("➕ Track added to the playlist.")
        print("Waiting for the next track...")
        time.sleep(60)
        return None

class Authentication:
    def __init__(self):
        pass

    @staticmethod
    def user_lib():
        scope = 'user-read-playback-state user-library-read playlist-modify-public playlist-modify-private playlist-read-private'
        client_id = 'REDACTED'
        client_secret = 'REDACTED'
        redirect_uri = 'REDACTED' 
        sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
            client_id=client_id,
            client_secret=client_secret,
            redirect_uri=redirect_uri,
            scope=scope
        ))
        return sp

    

        
        
    