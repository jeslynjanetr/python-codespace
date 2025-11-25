def save_contact():
    with open("contacts.txt","a")as file:
        name=input("enter name:")
        phone=input("enter phone:")
        email=input("enter email:")
        file.write(f"{name},{phone},{email}\n")
    print("contact saved! you can view the formate contact list in 'contacts.txt'.")
def formate_and_save_contacts():
    try:
        with open("contacts.txt","r")as file:
            lines=file.readlines()
        with open("contacts.txt","w") as file:
            file.write(f"{'line':<5} {'name':<20} {'phone no':<15} {'email id':<25}\n{'-'*65}\n")
            for i, line in enumerate(lines,1):
                name,phone,email=line.strip().split(",")
                file.write(f"{i:<5} {name:<20} {phone:<15} {email:<25}\n")
            print("contacts formatted and saved to 'contacts.txt'.")
    except FileNotFoundError:
       print("No contacts found.save a contact first.")
while True:
    choice=input("\nEMPLOYEE CONTACT DETAILS ENTRY USING FILES\n\n1.save contact\n2.format and save contact\n3.exit\nenter choice:")
    if choice=="1":
        save_contact()
    elif choice =="2":
        formate_and_save_contacts()
    elif choice =="3":
        break
    else:
        print("invalid choice. Try again!")    
                                

                    