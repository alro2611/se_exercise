new_list = []
def add_to_list():
    ask_user = input("Enter a value to add to the list: ")
    new_list.append(ask_user)
def remove_from_list():
    ask_user = input("Enter an index to remove from the list: ")
    if ask_user.isnumeric():
        index = int(ask_user)
        if index >= 0 and index < len(new_list):
            new_list.pop(index)
        else:
            print("Index out of range.")
    else:
        print("Please enter a valid number.")





def show_list():
    if len(new_list) == 0:
        print("List is empty")
    else:
        i = 0
        for item in new_list:
            print(str(i + 1) + ". " + item)
            i = i + 1















