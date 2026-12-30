class Book:
    def __init__(self, book_name, writer, cost):
        self.book_name = book_name
        self.writer = writer
        self.cost = cost

    def get_info(self):
        return f"Title: {self.book_name}\nAuthor: {self.writer}\nPrice: {self.cost}"


my_book = Book("Python Programming", "John Smith", 250000)

print(my_book.get_info())
