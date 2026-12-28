import json
from pokeapi import get_pokemon

try:
    with open('collection.json', 'r') as file:
        legacy_dex = json.load(file)
except FileNotFoundError:
    print("No collection.json file found. Migration cancelled.")
    exit()

def migrate_collection(legacy_dex):
    dex = []
    for mon in legacy_dex:
        if 'mon_id' not in mon:
            updated_mon = get_pokemon(mon['name'])
            if updated_mon is None:
                print(f'Failed to migrate: {mon['name']}')
                return
            updated_mon['shiny_status'] = mon['shiny']
            dex.append(updated_mon)
        else:
            dex.append(mon)
    with open('collection_v2.json','w') as file:
        json.dump(dex, file, indent=4)

    print("Migration complete.")

migrate_collection(legacy_dex)