#Lyndzee Raye G. Ocampo
class Song:
    def __init__(self, title, artist, album, releaseYear, language):
        self.title = title
        self.artist = artist
        self.album = album
        self.releaseYear = releaseYear
        self.language = language
   
    def __str__(self):
        return f"{self.title} - {self.artist} ({self.releaseYear}) [{self.album} | {self.language}]"

class Playlist:
    def __init__(self,name):
        self.name = name
        self.songs = []

    def addSong(self):
        title = input("What is the title of the song?: ").strip()
        artist = input("Who is the artist of the song?: ").strip()
        album = input("Which album is this song from?: ").strip()
        releaseYear = str(input("Which year was this released from? ")).strip()
        language = input("What language is the song in? ").strip()
        
        song = Song(title, artist, album, releaseYear, language)
        self.songs.append(song)
        print(f"\nUPDATED: Added {song} to {self.name}.\n")
        
    def getBytitle(self, targetTitle, caseSensitive=False):
        targetTitle = targetTitle.strip()
        matches = []
        for song in self.songs:
            songTitle = song.title.strip()
            if caseSensitive:
                if songTitle == targetTitle:
                    matches.append(song)
            else:
                if songTitle.lower() == targetTitle.lower():
                    matches.append(song)

        if matches:
            x = 1
            print(f"\nSongs named {targetTitle}:")
            for song in matches:
                print(f"{x}.) {song}")
                x += 1
            print(f"\n")
        else:
            print(f"No songs found with the name {targetTitle} in {self.name}.\n")
            
    def getByartist(self, targetArtist, caseSensitive=False):
        targetArtist = targetArtist.strip()
        matches = []
        for song in self.songs:
            songArtist = song.artist.strip()
            if caseSensitive:
                if songArtist == targetArtist:
                    matches.append(song)
            else:
                if songArtist.lower() == targetArtist.lower():
                    matches.append(song)

        if matches:
            x = 1
            print(f"\nSongs in {targetArtist}:")
            for song in matches:
                print(f"{x}.) {song}")
                x += 1
            print(f"\n")
        else:
            print(f"No songs by {targetArtist} found in {self.name}.\n")
    
    def getByalbum(self, targetAlbum, caseSensitive=False):
        targetAlbum = targetAlbum.strip()
        matches = []
        for song in self.songs:
            songAlbum = song.album.strip()
            if caseSensitive:
                if songAlbum == targetAlbum:
                    matches.append(song)
            else:
                if songAlbum.lower() == targetAlbum.lower():
                    matches.append(song)

        if matches:
            x = 1
            print(f"\nSongs in {targetAlbum}:")
            for song in matches:
                print(f"{x}.) {song}")
                x += 1
            print(f"\n") 
        else:
            print(f"No songs found for album {targetAlbum} in {self.name}.\n")
    
    def getByyear(self, targetYear, caseSensitive=False):
        targetYear = str(targetYear).strip()
        matches = []
        for song in self.songs:
            songYear = song.releaseYear.strip()
            if caseSensitive:
                if songYear == targetYear:
                    matches.append(song)
            else:
                if songYear.lower() == targetYear.lower():
                    matches.append(song)

        if matches:
            x = 1
            print(f"\nSongs from {targetYear}:")
            for song in matches:
                print(f"{x}.) {song}")
                x += 1
            print(f"\n")
        else:
            print(f"No songs found from year{targetYear} in {self.name}.\n")


    def getBylanguage(self, targetLanguage, caseSensitive=False):
        targetLanguage = targetLanguage.strip()
        matches = []
        for song in self.songs:
            songLanguage = song.language.strip()
            if caseSensitive:
                if songLanguage == targetLanguage:
                    matches.append(song)
            else:
                if songLanguage.lower() == targetLanguage.lower():
                    matches.append(song)

        if matches:
            x = 1
            print(f"\nSongs in {targetLanguage}:")
            for song in matches:
                print(f"{x}.) {song}")
                x += 1
            print(f"\n")
        else:
            print(f"No songs in {targetLanguage} in {self.name}.\n")
    
    
     
    def getAll(self):
        x = 1
        songs = self.songs
        print(f"Showing all songs in {self.name}:")
        for song in songs:
            print(f"{x}.) {song}")
            x += 1

    def delByartist(self, targetArtist, caseSensitive=False):
        targetArtist = targetArtist.strip()
        deleted = []
        remaining = []
        for song in self.songs:
            songArtist = song.artist.strip()
            if caseSensitive:
                if songArtist == targetArtist:
                    deleted.append(song)
                else:
                    remaining.append(song)
            else:
                if songArtist.lower() == targetArtist.lower():
                    deleted.append(song)
                else:
                    remaining.append(song)

        self.songs = remaining

        if deleted:
            x = 1
            print(f"\nUPDATED: Deleted songs by {targetArtist} from {self.name}:")
            for song in deleted:
                print(f"{x}.) {song}")
                x += 1
            print("\n")
        else:
            print(f"\nNo songs by {targetArtist} found in {self.name}.\n")

    def delByalbum(self, targetAlbum, caseSensitive=False):
        targetAlbum = targetAlbum.strip()
        deleted = []
        remaining = []
        for song in self.songs:
            songAlbum = song.album.strip()
            if caseSensitive:
                if songAlbum == targetAlbum:
                    deleted.append(song)
                else:
                    remaining.append(song)
            else:
                if songAlbum.lower() == targetAlbum.lower():
                    deleted.append(song)
                else:
                    remaining.append(song)

        self.songs = remaining

        if deleted:
            x = 1
            print(f"\nUPDATED: Deleted songs in {targetAlbum} from {self.name}:")
            for song in deleted:
                print(f"{x}.) {song}")
                x += 1
            print("\n")
        else:
            print(f"\nNo songs in {targetAlbum} found in {self.name}.\n")

    def delByyear(self, targetYear, caseSensitive=False):
        targetYear = targetYear.strip()
        deleted = []
        remaining = []
        for song in self.songs:
            songYear = song.releaseYear.strip()
            if caseSensitive:
                if songYear == targetYear:
                    deleted.append(song)
                else:
                    remaining.append(song)
            else:
                if songYear.lower() == targetYear.lower():
                    deleted.append(song)
                else:
                    remaining.append(song)

        self.songs = remaining

        if deleted:
            x = 1
            print(f"\nUPDATED: Deleted songs from {targetYear} from {self.name}:")
            for song in deleted:
                print(f"{x}.) {song}")
                x += 1
            print("\n")
        else:
            print(f"\nNo songs in {targetYear} found in {self.name}.\n")

    def delBylanguage(self, targetLanguage, caseSensitive=False):
        targetLanguage = targetLanguage.strip()
        deleted = []
        remaining = []
        for song in self.songs:
            songLanguage = song.language.strip()
            if caseSensitive:
                if songLanguage == targetLanguage:
                    deleted.append(song)
                else:
                    remaining.append(song)
            else:
                if songLanguage.lower() == targetLanguage.lower():
                    deleted.append(song)
                else:
                    remaining.append(song)

        self.songs = remaining

        if deleted:
            x = 1
            print(f"\nUPDATED: Deleted songs in {targetLanguage} from {self.name}:")
            for song in deleted:
                print(f"{x}.) {song}")
                x += 1
            print("\n")
        else:
            print(f"\nNo songs in {targetLanguage} found in {self.name}.\n")





















   
