# Create a class *Movie* whose constructor accepts:
# * movie name
# * hero
# * rating
# Add a method to check:
# * If rating ≥ 7 → print “Hit movie”
# * Else → print “Average movie”
class Movie:
    def __init__(self,movie_name,hero,rating):
        self.movie_name=movie_name
        self.hero=hero
        self.rating=rating
    def check_hit(self):
        if self.rating >=7:
            print(f"{self.movie_name} is a good movie")
        else:
            print(f"{self.movie_name} is an Average Movie")
m1=Movie('Eko','Sandeep',9)
m2=Movie('Ab','zzz',5)
m1.check_hit()
m2.check_hit()