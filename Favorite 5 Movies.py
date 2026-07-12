top25film = ["The Shawshank Redemption","The Godfather","The Dark Knight","The Godfather 2","12 Angry Men", \
"The Lord Of The Rings: The Return Of The King","Schindler's List","The Lord Of The Rings: The Fellowship Of The Ring", \
"Pulp Fiction","The Good, The Bad And The Ugly","The Lord Of The Rings: The Two Towers","Forrest Gump", \
"Fight Club","Inception","Star Wars: Epside V -The Empire Strikes","The Matrix","Interstellar","GoodFellas", \
"One Flew Over The Cuckoo's Nest","Seven","It's A Wonderful Life","The Silence Of The Lambs","Saving Private Ryan", \
"Seven Samurai","The Green Mile"]

bookmark = []

print("#" * 40)
print(" The Top 25 Film In The History ".center(40,"#"))
print("#" * 40)

i = 0
while i < 25 :

    print(f"#{str((i+1)).zfill(2)} {top25film[i]}")

    i += 1
    
print("\n")
print("Notes:\nChoose Only Movie Number\nYou Only Have 5 Places Available In Bookmark\n")
print(" Choose Your 5 Favorite Movies And Add Them To Your Bookmark ".center(70,'#'))

v = 5
u = 0

while v > 0 :

    num = int(input(f"Choose Your '{u+1}' Movie: "))

    if num > 0 and num <= 25 :

        bookmark.append(top25film[num - 1])

        print(bookmark)

        v -= 1
        u += 1

        if v == 0 :

            print("You Finished!")

            print(f"Your Book Mark Now: {bookmark}")

        else :

            print(f"You Have Now {v} Empty Places In Your Book Mark")
    
    else :
        print("Wrong Choice, Try Again")