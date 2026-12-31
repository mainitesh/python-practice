contacts = {}
for i in range(3):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    contacts[name] = phone
print(contacts)

# Search for a contact
search_name = input("Enter name to search: ")
if search_name in contacts:
    print(f"{search_name}'s phone number is {contacts[search_name]}")
else:   
    print(f"{search_name} not found in contacts.")