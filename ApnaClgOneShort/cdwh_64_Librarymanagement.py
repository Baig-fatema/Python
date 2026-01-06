print("Library management Class")
class Library:
    def __init__(self,no_of_books,Books):
        self.no_of_books=no_of_books
        self.Books=Books
    def showBooks(self):
        print(self.Books)
    def AddBook(self,book_name):
        self.Books.append(book_name)
        self.no_of_books+=1
    def  get_numberofbooks(self):
        l=len(self.Books)
        print("Number of Books: ",l)

lib1=Library(3,["abc","xyz","pqr"])
lib1.showBooks()
lib1.get_numberofbooks()
lib1.AddBook("LMN")
lib1.get_numberofbooks()
lib1.showBooks()
