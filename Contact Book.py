contacts = []
def main():
    menu = "======CONTACT-BOOK======"
    print(menu)
    while True:
        choice = int(input("enter choice: "))
        if choice == 1:
           
            add_contact()
        elif choice == 2:
           search_contact()
        elif choice == 3:
            delete_contact()
        elif choice == 4:
            print("EXIT!")
            break
        else:
            print("Enter valid no!")
def add_contact():
    name = input("enter name: ")
    no = input("enter contact-no: ")
    book = {name : no}
    print(book)
    
    contacts.append(book)
def search_contact():
    search_no = input("enter name: ")
    for book in contacts:
        if search_no in book:
            print(book)
        else:
            print("CONTACT NOT FOUNND!")
def delete_contact():
    del_no = input("enter name: ")
    for book in contacts:
        if del_no in book:
            contacts.remove(book)
        else:
            print("CONTACT NOT FOUNND!")
main()
