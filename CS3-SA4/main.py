#Khalix Coloma
from Aguas import Song
from Ocampo import Playlist

print(f"-------BUMPIN~PLAYER-------\nWelcome to Bumpin Player!")
playlistName = input("What is the name of your playlist? ")
playlistName = Playlist(playlistName)
while True:
    print("-" * 27)
    print("~~What do you want to do?~~\n1: Add Songs\n2: Get Songs\n3: Get all Songs\n4: Delete Songs\n5: Exit")
    action = input("Enter Number: ")
    print("-" * 27)
    if action == "1":
        playlistName.addSong()
        
    elif action == "2":
        print("How do you want to get songs?\n1: Title\n2: Artist\n3: Album\n4: Release Year\n5: Language")
        method = input("Enter number: ")
        if method == "1":
            targetTitle = input("Enter the title you want to look for: ")
            playlistName.getBytitle(targetTitle)

        elif method == "2":
            targetArtist = input("Enter the artist you want to look for: ")
            playlistName.getByartist(targetArtist)
            
        elif method == "3":
            targetAlbum = input("Enter the album you want to browse: ")
            playlistName.getByalbum(targetAlbum)
        
        elif method == "4":
            targetYear = input("Enter the year you want to browse: ")
            playlistName.getByyear(targetYear)
            
        elif method == "5":
            targetLanguage = input("Enter at language you want to browse: ")
            playlistName.getBylanguage(targetLanguage)
            
    elif action == "3":
        playlistName.getAll()

    elif action == "4":
        print("How do you want to get songs?\n1: Title\n2: Artist\n3: Album\n4: Release Year\n5: Language")
        method = input("Enter number: ")
        if method == "1":
            targetTitle = input("Enter the title you want to look for: ")
            playlistName.delBytitle(targetTitle)

        elif method == "2":
            targetArtist = input("Enter the artist you want to look for: ")
            playlistName.delByartist(targetArtist)
            
        elif method == "3":
            targetAlbum = input("Enter the album you want to browse: ")
            playlistName.delByalbum(targetAlbum)
        
        elif method == "4":
            targetYear = str(input("Enter the year you want to browse: "))
            playlistName.delByyear(targetYear)
            
        elif method == "5":
            targetLanguage = input("Enter at language you want to browse: ")
            playlistName.delBylanguage(targetLanguage)
            
    elif action == "5":
        break
        

