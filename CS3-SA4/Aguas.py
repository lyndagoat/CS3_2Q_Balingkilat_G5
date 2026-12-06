#Arkim Nicholas M. Aguas
class Song:
    def __init__(self, title, artist, album, releaseYear, language):
        self.title = title
        self.artist = artist
        self.album = album
        self.releaseYear = releaseYear
        self.language = language
   
    def __str__(self):
        return f"{self.title} - {self.artist} ({self.releaseYear}) [{self.album} | {self.language}]"
      
