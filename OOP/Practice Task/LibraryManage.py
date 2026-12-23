class Book:
    def __init__(self,title,author,book_id):
        self.title=title
        self.author=author
        self.book_id=book_id
        self.is_available=True
        
    def display_details(self):
        print("====Book Details=====")
        print("Title  :",self.title)
        print("Author :",self.author)
        print("Book ID:",self.book_id)
        if self.is_available==True:
            print("Status:Available")
        else:
            print("Status:Borrowed")

class Library():
    def __init__(self):
        self.books=[]
    
    def add_book(self,book):
        self.books.append(book)
        
    def display_books(self):
        print("====Books====")
        
        for book in self.books:
            book.display_details()
    
    def borrow_book(self,book_id):
        
        found=False
        
        for book in self.books:
            if book.book_id==book_id:
                found=True
                
                if book.is_available:
                    print( f"{book.title} borrowed successfully!")
                    book.is_available = False
                else:
                    print("Book is already borrowed!")
                    
            break
        
        if not found:
            print("Book not found!")
        
    def return_book(self,book_id):
            found=False

            for book in self.books:
                    if book.book_id==book_id:
                        found=True
                        
                        if book.is_available:
                            print("Book is already available")
                        else:
                            print( f"{book.title} returned successfully!")
                            book.is_available = True
                            
                        break
                
            if not found:
                    print("Book not found!")
    
    def search_book(self,book_id):
         
        found=False
        
        for book in self.books:
            if book.book_id==book_id:
                found=True
                book.display_details()
                break
        
        if not found:
            print("Book not found!")
            
    def remove_book(self, book_id):
        found = False

        for book in self.books:
            if book.book_id == book_id:
                found = True

                if book.is_available:
                    self.books.remove(book)
                    print("Book removed successfully!")
                else:
                    print("Cannot remove borrowed book!")

                break

        if not found:
            print("Book not found!")
    
    def display_available_books(self):
        found=False
        for book in self.books:
            if book.is_available:
                book.display_method()
                found=True
            
        if not found:
            print("No available books!")
            
    def display_borrow_books(self):
        found=False
        for book in self.books:
            if book.is_available==False:
                book.display_method()
                found=True
            
        if not found:
            print("No borrowed books!")
    

        
        
            
library = Library()

book1 = Book("Python Programming", "John Smith", 101)
book2 = Book("Data Science", "Mark Lee", 102)

library.add_book(book1)
library.add_book(book2)
library.borrow_book(101)
library.remove_book(101)
library.remove_book(102)
library.remove_book(999)
# library.display_books()