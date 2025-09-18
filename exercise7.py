class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
   
    def display_info(self):
        print(f"Title: {self.title}, Author: {self.author}, Year: {self.year}")
# Create a list of Book objects
books = [
    Book("history of biu", "dr. usman bukar", 2012),
    Book("sweet sixteen", "hajara", 2020),
    Book("the indenpence", "non", 2018),
    Book("the young shall grow", "null", 2024),
    Book("code", "muhammad aliyu bukar", 2026)
]
# Loop through the list and call display_info() for each book
for book in books:
    book.display_info()