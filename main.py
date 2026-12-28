import json #Imports the json module to allow collection data to be saved and loaded
from pokeapi import get_pokemon

#Attempts to load a saved Pokémon collection, or creates a new one if none exist
try:
    with open("collection_v2.json", 'r') as file:
        dex = json.load(file)
except FileNotFoundError:
    dex = [
    ]

def save_collection(dex):
    with open('collection_v2.json', 'w') as file:
        json.dump(dex, file, indent=4)

def add_mon(dex): # Function to add a Pokémon to the collection
    mon_name = input("Enter Pokémon name or Pokédex ID: ").lstrip('0')
    return_pokemon = get_pokemon(mon_name)
    if return_pokemon is None:
        return
    for mon in dex: #Iterates through the list of dictionaries to check if the Pokémon is already in the collection
        if mon['mon_id'] == return_pokemon['mon_id']:
            return print(f"{mon['mon_name']} is already in your collection.")
            
    shiny_status = input("Is it shiny? (yes/no): ")
    if shiny_status.lower() == 'yes':
        shiny_status = True
    else:
        shiny_status = False
    return_pokemon['shiny_status'] = shiny_status

    dex.append(return_pokemon)
    print(f'{return_pokemon['mon_name']} has been added to your collection.')
    save_collection(dex)

def remove_mon(dex): # Function to remove a Pokémon from the collection
    mon_name = input("Enter the name or ID of the Pokémon to remove: ")

    #Attempts to convert input to an int in case the user inputs a Pokédex ID. This prevents having to
    #write a whole 'elif' statement.
    try:
        mon_name = int(mon_name)
    except ValueError:
        pass
    found = False
    for mon in dex:
        if mon['mon_name'].lower() == str(mon_name).lower() or mon['mon_id'] == mon_name:
            found = True
            dex.remove(mon)
            save_collection(dex)
            print(f"{mon['mon_name']} has been removed from your collection.")
    if not found:
        print(f'{mon_name} not found in your collection.')

def search_collection(dex): #Allows the user to search for a Pokémon in their collection by name
    found = False
    search_option = input("Search initiated. Would you like to search by name, type, ID, or shiny status? ")
    if search_option.lower() == 'name':
        mon_name = input("Enter Pokémon name: ")
        for mon in dex:
            if mon['mon_name'].lower() == mon_name.lower():
                found = True
                print(f"{mon['mon_id']} {mon['mon_name']}: {', '.join(mon['mon_types']).upper()}  shiny: {mon['shiny_status']}")
                print(f'{mon_name} Status: Registered')
                if mon['shiny_status']:
                    print("\nIt's a shiny Pokémon!")
        if not found:
            print(f"{mon_name} not found in your collection.")

    elif search_option.lower() == 'type':
        mon_type = input("Enter Pokémon type:").strip().lower()
        for mon in dex:
            if mon_type in mon['mon_types']:
                found = True
                print(f"{mon['mon_id']} {mon['mon_name']}: {', '.join(mon['mon_types']).upper()}    shiny: {mon['shiny_status']}")
        if not found:
            print(f"No Pokémon of type {mon_type.upper()} found in your collection.")

    elif search_option.lower() == 'id':
        mon_id = int(input("Enter Pokédex ID: "))
        for mon in dex:
            if mon['mon_id'] == mon_id:
                found = True
                print(f"{mon['mon_id']} {mon['mon_name']}: {', '.join(mon['mon_types']).upper()}     shiny: {mon['shiny_status']}")
        if not found:
            print(f"No Pokémon with ID {mon_id} found in your collection.")

    elif search_option.lower() == 'shiny':
        shiny_option = input("Filter by shiny or nonshiny? ")
        if shiny_option.lower() == 'shiny':
            for mon in dex:
                if mon['shiny_status']:
                    found = True
                    print(f"{mon['mon_id']} {mon['mon_name']}: {', '.join(mon['mon_types']).upper()}")
            if not found:
                print("No shiny Pokémon found in your collection.")
        elif shiny_option.lower() == 'nonshiny':
            for mon in dex:
                if not mon['shiny_status']:
                    found = True
                    print(f"{mon['mon_id']} {mon['mon_name']}: {', '.join(mon['mon_types']).upper()}")
            if not found:
                print("No nonshiny Pokémon found in your collection.")

def view_collection(dex): # Function to view the entire Pokémon collection
    if not dex:
        print("Your collection is empty.")
    else:
        print("Your Pokémon Collection:")
        for mon in dex:
            shiny_status = "Shiny" if mon['shiny_status'] else "Not Shiny"
            print(f"{mon['mon_id']} {mon['mon_name']}: {', '.join(mon['mon_types']).upper()}     shiny: {mon['shiny_status']}")
        

options = ['1) Add Pokémon','2) Remove Pokémon','3) Search Collection','4) View Collection','5) Exit']

print("=== POKÉLLECT COLLECTION MANAGER ===")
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