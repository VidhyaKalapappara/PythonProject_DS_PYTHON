# Create a class *Book* with constructor values:
# * title
# * author
# * price
# Add a method to display all book details.
class Book:
    def __init__(self,title,author,price):
        self.author=author
        self.title=title
        self.price=price
    def book_details(self):
        print(self.title)
        print(self.author)
        print(self.price)
b1=Book('alchemist','paulo coelo',1000)
b1.book_details()
