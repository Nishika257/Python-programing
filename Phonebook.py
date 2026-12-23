import sys

def initial_phonebook():
    rows, cols = int(input("Please enter initial number of contacts"))

    phone_book = []
    print(phone_book)
    for i in range(rows):
        print("\nEnter contact %d detils in the following order (ONLY):" % (i+1))
        print("NOTE: * indicates mandory fields")
        temp = []

        for j in range(cols):
            if j == 0:
                temp.ppend(str(input("Enter name*: ")))
                if temp[j] == '' or temp[j] == ' ':
                    sys.exit(
                        "name is mandory field. Process exiting due to blank field...")

            if j  == 1:
                temp.append(int(input("Enter Number*: ")))

            if j == 2:
                temp.ppend(str(input("Enter e-mail address: ")))

                if temp[j] ==  '' or temp[j] == ' ':
                    temp[j] = None

            if j == 3:
                temp.append(str(input("Enter date of birth(dd/mm/yy): ")))

                if temp[j] == '' or temp[j] == ' ':
                    temp[j] = None
            if j == 4:
                temp.append(
                    str(input("Enter category(family/Friends/Work/Other): ")))

                if temp[j] == "" or temp[j] == ' ':
                    temp[j] = None

        phone_book.append(temp)

    print(phone_book)
    return phone_book

def menu():
    print("********************************************************************************")
    print("\t\t\tSMartPHONE DIRECTIRY", flush=False)
    print('********************************************************************************')
    print("\tYou cn now perform the following opertions on this phonebook\n")
    print("1. add a new contact")
    print("2. Remove an existing contact")
    print("3. Delete all contact")
    print("4. Search for a contact")
    print("5. Display all contact")
    print("6. Exit Phonebook")

    choice = int(input("Please enter your choice: "))

    return choice

def add_contact(pb):
    dip = []
    for i in range(len(pb[0])):
        if i == 0:
            dip.append(str(input("Enter name: ")))
        if i == 1:
            dip.append(str(input("Enter number: ")))
        if i == 2:
            dip.append(str(input("Enter e-mail address: ")))
        if i == 3:
            dip.append(str(input("Enter date of birth(dd/mm/yy): ")))
        if i == 4:
            dip.append(str(input("Enter caregory(Family/Friends/Work/Other): ")))
    pb.append(dip)
    return pb

def remove_existing(pb):
    quary = str(input("Please enter the anme of the contact you wish to remove: "))
    temp = 0

    for i in range(len(pb)):
        if quary == pb[i][0]:
            temp += 1
            print(pb.pop(i))
            print("This quary has now been removed")

            return pb
    if temp == 0:
        print("Sorry, you have entered an invalid quary. \nPlease recheck and try again later.")
        return pb

def delete_all(pb):
    return pb.clear()

def search_existion(pb):
    choice = int(input("Enter search criteria\n\n\n 1. Name\n2. Number\n3. Email-id\n.DOB\n5. Catogary(Family/Friends/Work/Other)\ \nPlease enter: "))
    temp = []
    check = -1

    if choice == 1:
        quary = str(input("Please enter the name of the contact you wish to search"))
        for i in range(len(pb)):
            if quary == pb[i][0]:
                check = i 
                temp.append(pb[i])

    elif choice == 2:
            quary = str(input("Please enter the number of the contact you wish to search"))
            for i in range(len(pb)):
                if quary == pb[i][1]:
                    check = i 
                    temp.append(pb[i])

    elif choice == 3:
            quary = str(input("Please enter the e-mail ID\ of the contact you wish to search"))
            for i in range(len(pb)):
                if quary == pb[i][2]:
                    check = i 
                    temp.append(pb[i])

    elif choice == 4:
            quary = str(input("Please enter the DOB (in dd/mm/yy format ONLY)\ of the contact you wish to search"))
            for i in range(len(pb)):
                if quary == pb[i][3]:
                    check = i 
                    temp.append(pb[i])

    elif choice == 5:
            quary = str(input("Please enter the Category of the contact you wish to search"))
            for i in range(len(pb)):
                if quary == pb[i][4]:
                    check = i 
                    temp.append(pb[i])

    else:
        print("Envalid search criteria")
        return -1


    if check == -1:
        return -1

    else:
        display_all(temp)
        return check


def display_all(pb):
    if not pb:
        print("List is empty: []")
    else:
        for i in range(len(pb)):
            print(pb[i])

def thanks():
    print("************************************************************************")
    print("thank you for using our smartphone directory system.")
    print("please visit again!")
    print("************************************************************************")
    sys.exit("Goodbye, have a nice day ahead!")

print("...........................................................................")
print("hello dear user,welcome to our smartphone directory system")
print("You may now proceed to explore this directory")
print("..............................................................................")     
            

                                       