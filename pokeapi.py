import requests

def get_pokemon(mon_name):
    """
    Retrieve and process Pokémon data from PokéAPI.

    Args:
        mon_name (str): Name of the Pokémon to retrieve.

    Returns:
        dict: Pokémon information, including ID, name,
              height (m), weight (kg), and types.
        None: If retrieval fails or input is invalid.
    """
    request_pokemon = mon_name.strip().lstrip('0')
    if not request_pokemon: #i.e. If the user enters nothing
        print("Please enter the name of a Pokémon.")
    else:
        try:
            response = requests.get( #Attempts to call PokéAPI
                f'https://pokeapi.co/api/v2/pokemon/{request_pokemon.lower()}', timeout = 10
            )

            if response.status_code == 200: #Checks if API call was successful
                data = response.json()

                #Storing Pokémon type(s) in a list supports dual-type entries and simplifies
                #searching/filtering by type
                mon_types_list = [] 
                for t in data['types']:
                    mon_types_list.append(t['type']['name'])
                return_pokemon = {
                    'mon_id': data['id'],
                    'mon_name': data['name'],
                    'mon_height': data['height']/10,
                    'mon_weight': data['weight']/10,
                    'mon_types': mon_types_list
                }
                return return_pokemon
            elif response.status_code == 404:
                print('404: Pokémon not found.')
            else:
                print(f'{response.status_code}: {response.reason}')
        
        except requests.exceptions.Timeout:
            print('An error occurred: request timed out')
        except requests.exceptions.ConnectionError:
            print('An error occurred: unable to connect to PokéAPI')
        except requests.exceptions.JSONDecodeError:
            print('An error occurred: Invalid JSON response')
        except requests.RequestException as error:
            print(f"Request failed: {error}")
    
    return None