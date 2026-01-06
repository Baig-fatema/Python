print("************* LIBRARY MANAGEMENT SYSTEM *************************")
print("------ Choose from the follwing --------------")
print("     1. Show Available.")
print("     2. Add new Book. ")
print("     3. Show Issued Books.")
print("     4. Issue Book.    ")
print("     5. return Book.")
print("     6.Quite.")
book={
    "The Black days":"Ar rehman",
    "The visionary of India":"APJ kalam",
    "The malody":"RK narayan",
    "Biograpy":"Karan johar"
}
issued={
    "Fairy Tale":"farahan akhtar",
    "Wisdom":"ceilly murphy"
}
while True:
    choice=int(input("Enter your choice: "))
    if choice==1:
        print("------------ AVAILABE BOOKS: ------------------")
        print(book)
            
    elif choice==3:
        print("----------------ISSUED BOOKS : -----------------")
        print(issued) 
    elif choice==2:
        print("---------- ADD NEW BOOK -------------------------")
        bookname=input("Enter the book name: ")
        author=input("Enter the author name: ")
        if(book.__contains__(bookname) or issued.__contains__(bookname)):
            print("Book is already available or issued or present in the collection") 
        else:
            book.update({bookname:author})
    elif choice==4:
        print("--------------- ISSUE NEW  BOOK: ----------------")
        bookname=input("Enter the book name: ")
        author=input("Enter the author name: ")
        if(book.__contains__(bookname)):
            book.pop(bookname)
            issued.update({bookname:author})
            print("book is successfully issued...")
        else:
            print("Book is not available now...")
    elif choice==5:
        print("------------------- RETURN THE BOOK -----------------")
        bookname=input("Enter the book name: ")
        author=input("Enter the author name: ")
        if issued.__contains__(bookname):
            issued.pop(bookname)
            book.update({bookname:author})
            print("Book is successfully returned...")
        else:
            print("Book is not in the issue list.")
    elif choice==6:
        exit()        
    else:
        print("Invalid Choice.")
                                              