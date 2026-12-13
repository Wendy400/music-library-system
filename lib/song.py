class Song:
    count = 0
    genres = set()
    artists = set()
    genre_count = {}
    artist_count = {}

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        Song.count += 1
        Song.genres.add(genre)
        Song.artists.add(artist)
        Song.genre_count[genre] = Song.genre_count.get(genre, 0) + 1
        Song.artist_count[artist] = Song.artist_count.get(artist, 0) + 1

# song1 = Song("99 Problems", "Jay Z", "Rap")
# song2 = Song("Halo", "Beyonce", "Pop")
# song3 = Song("Smells Like Teen Spirit", "Nirvana", "Rock")
# song4 = Song("Out of Touch", "Hall and Oates", "Pop")
# song5 = Song("Sara Smile", "Hall and Oates", "Pop")        

# print(Song.count)
# print(Song.genres)
# print(Song.artists)
# print(Song.genre_count)