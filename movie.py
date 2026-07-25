class movie:
    def __init__(self, movie_name, director_name, rating , year, buget, collection):
        self.movie_name = movie_name
        self.director_name = director_name
        self.rating = rating
        self.year = year
        self.budget = buget
        self.collection = collection

movie1 = movie("pushpa 2", "sukumar",9.5, 2024, 350, 1879)
movie2 = movie("bahubali 2 ", "rajamouli",9.8, 2018, 250, 1810)
print("Movie 1:", movie1.movie_name, movie1.director_name, movie1.rating, movie1.year, movie1.budget, movie1.collection)
print("Movie 2:", movie2.movie_name, movie2.director_name, movie2.rating, movie2.year, movie2.budget, movie2.collection)
