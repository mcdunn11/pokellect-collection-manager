import json #Imports the json module to allow collection data to be saved and loaded

try:
    with open("collection.json", "r") as file:
        dex = json.load(file) #Loads the collection.json file so that previously saved Pokémon can be accessed
except FileNotFoundError:
    dex = [ #Creates a new dex if no collection.json file is found
    ]

def save_collection(dex): # Saves the collection to a JSON file
    with open("collection.json", "w") as file:
        json.dump(dex, file, indent=4)

def add_mon(dex): # Function to add a Pokémon to the collection
    name = input("Enter Pokémon name: ")
    for mon in dex: #Iterates through the list of dictionaries to check if the Pokémon is already in the collection
            if mon['name'].lower() == name.lower():
                return print(f"{name} is already in your collection.")
    pokemon_type = input("Enter Pokémon type: ")
    pokedex_id = input("Enter Pokédex ID: ")
    shiny = input("Is the Pokémon shiny? (yes/no): ")
    if shiny.lower() == 'yes':
        shiny = True
    else:
        shiny = False

    pokemon = { #Creates a new dictionary containing the name, type, Pokédex ID number, and shiny status of the Pokémon collected
        'name': name,
        'type': pokemon_type,
        'id': pokedex_id,
        'shiny': shiny
    }
    dex.append(pokemon)
    save_collection(dex)

def remove_mon(dex): # Function to remove a Pokémon from the collection
    name = input("Enter the name or ID of the Pokémon to remove: ")
    found = False
    for mon in dex:
        if mon['name'].lower() == name.lower() or mon['id'] == name:
            found = True
            dex.remove(mon)
            save_collection(dex)
            print(f"{name} has been removed from your collection.")
    if not found:
        print(f'{name} not found in your collection.')

def search_collection(dex): #Allows the user to search for a Pokémon in their collection by name
    found = False
    search = input("Search initiated. Would you like to search by name, type, ID, or shiny status? ")
    if search.lower() == 'name':
        name = input("Enter Pokémon name: ")
        for mon in dex:
            if mon['name'].lower() == name.lower():
                found = True
                print(f'{name} Status: Registered')
                print(f"{mon['name']} is a {mon['type']} type Pokémon. Pokédex ID: {mon['id']}.")
                if mon['shiny']:
                    print("\nIt's a shiny Pokémon!")
        if not found:
            print(f"{name} not found in your collection.")
    elif search.lower() == 'type':
        pokemon_type = input("Enter Pokémon type:")
        for mon in dex:
            if mon['type'].lower() == pokemon_type.lower():
                found = True
                print(f"{mon['name']} is a {mon['type']} type Pokémon. Pokédex ID: {mon['id']}.")
                if mon['shiny']:
                    print("\nIt's a shiny Pokémon!")
        if not found:
            print(f"No Pokémon of type {pokemon_type} found in your collection.")
    elif search.lower() == 'id':
        id = input("Enter Pokédex ID: ")
        for mon in dex:
            if mon['id'] == id:
                found = True
                print(f"{mon['name']} is a {mon['type']} type Pokémon. Pokédex ID: {mon['id']}.")
                if mon['shiny']:
                    print("\nIt's a shiny Pokémon!")
        if not found:
            print(f"No Pokémon with ID {id} found in your collection.")
    elif search.lower() == 'shiny':
        shiny = input("Are you looking for shiny Pokémon? (yes/no): ")
        if shiny.lower() == 'yes':
            for mon in dex:
                if mon['shiny']:
                    found = True
                    print(f"{mon['name']} is a shiny {mon['type']} type Pokémon. Pokédex ID: {mon['id']}.")
            if not found:
                print("No shiny Pokémon found in your collection.")

def view_collection(dex): # Function to view the entire Pokémon collection
    if not dex:
        print("Your collection is empty.")
    else:
        print("Your Pokémon Collection:")
        for mon in dex:
            shiny_status = "Shiny" if mon['shiny'] else "Not Shiny"
            print(f"{mon['name']} - Type: {mon['type']}, ID: {mon['id']}, Status: {shiny_status}")
        

options = ['1) Add Pokémon','2) Remove Pokémon','3) Search Collection','4) View Collection','5) Exit']

print("=== POKÉMON COLLECTION MANAGER ===")
keep_running = True
while keep_running:
    for option in options:
        print(option)

    choice = input("Type the number of your choice: ")

    if choice == '1' or choice.lower() == 'add':
        add_mon(dex)
    elif choice == '2' or choice.lower() == 'remove':
        remove_mon(dex)
    elif choice == '3' or choice.lower() == 'search':
        search_collection(dex)
    elif choice == '4' or choice.lower() == 'view':
        view_collection(dex)
    elif choice == '5' or choice.lower() == 'exit':
        print("Exiting the Pokémon Collection Manager. Goodbye!")
        keep_running = False
    else:
        print("Option not recognized. Please enter a valid number from the menu.")