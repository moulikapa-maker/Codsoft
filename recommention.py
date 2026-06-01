movies = {
    "Action": ["KGF", "Vikram", "RRR", "Beast"],
    "Romance": ["96", "Kannum Kannum Kollaiyadithaal", "Notebook"],
    "Comedy": ["Vadivelu Nonstop", "Julayi", "F2"],
    "Thriller": ["Vikram Vedha", "Ratsasan", "Master"]
}

def recommend(genre):
    genre = genre.capitalize()
    if genre in movies:
        print("\nRecommended Movies for", genre, ":")
        for movie in movies[genre]:
            print("-", movie)
    else:
        print("Sorry! Genre not found.")
        print("Available genres:", list(movies.keys()))

print("🎬 Movie Recommendation System")
print("Available genres: Action, Romance, Comedy, Thriller")

while True:
    user = input("\nEnter genre (or 'quit' to exit): ")
    if user.lower() == "quit":
        print("Thank you!")
        break
    recommend(user)