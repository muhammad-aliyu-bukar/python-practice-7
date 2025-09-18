class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def display_info(self):
        """Prints the book's details in the required format."""
        print(f"Title: {self.title}, Author: {self.author}, Year: {self.year}")


b = Book('1984', 'George Orwell', 1949)
b.display_info()



class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
   
    def display_info(self):
        print(f"Title: {self.title}, Author: {self.author}, Year: {self.year}")
book = Book("1984", "George Orwell", 1949)
book.display_info()

#the `Book` class is defined with an initializer method (`__init__`) that sets the `title`, `author`, and `year` attributes.
#`display_info` method prints the book's details in the specified format using an f-string.