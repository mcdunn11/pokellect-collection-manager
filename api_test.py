import requests
from pokeapi import get_pokemon

def show_pokemon(return_pokemon):
    print(f'ID: {return_pokemon['mon_id']}\n')
    print(f'Name: {return_pokemon['mon_name']}\n')
    print(f'Height: {return_pokemon['mon_height']}\n')
    print(f'Weight: {return_pokemon['mon_weight']}\n')
    print(f'Types: {", ".join(return_pokemon['mon_types']).upper()}')

request_pokemon = input("Enter a Pokémon name: ")
return_pokemon = get_pokemon(request_pokemon)
show_pokemon(return_pokemon)
