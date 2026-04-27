contacts = []
while True: 
    name = input(" Please enter the name of a new contact: ")
    phone_number = input(" Please enter the phone number: ")
    email = input("Please enter the email address: ")
    
    #add a dictionary per contact to a list
    contact = {
        "name": "Alisa",
        "phone": "12345",
        "email": "bla.com"
        }
    #add to the list
    contacts.append(contact)

    #ask again if the user wants to add another contact
    another_contact = input( "Would you like to add another new contact?" )
    if another_contact == "yes":
        continue 
    else: 
        break
#printing the entire list in an appealing way
for contact in contacts:
    print("✍️ " + contact["name"])
    print("📞" + contact["phone"])
    print("📧" + contact["email"])
#deleting contacts
while True:
    delete_contact = input(" Do you want to delete the contact? ")
    if delete_contact == "yes":
        num = int(input(" Enter the position of the contact: "))
        index = num - 1
        contacts.pop(index)
    else: 
        break




    
