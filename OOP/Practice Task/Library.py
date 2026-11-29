class Book():
    def __init__(self,title,author):
        self.title=title
        self.author=author

    def book_info(self):
        print("=====Book Details=====")
        print("Book title :",self.title)
        print("Book Author:",self.author)
        
class Ebook(Book):
    def __init__(self, title, author,file_size):
        super().__init__(title, author)
        self.file_size=file_size
        
    def ebook_info(self):
        self.book_info()
        print("File Size:",self.file_size)
        
book1=Ebook("Python Programmning","John Doe","15 MB")

book1.ebook_info()