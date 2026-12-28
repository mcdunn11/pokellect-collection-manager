# Pokéllect — Pokémon Collection Manager

Pokéllect is a Python-based application for managing and organizing personal Pokémon collections. It integrates with PokéAPI to automatically retrieve accurate Pokémon data and is being developed incrementally toward a full-stack web application.

## Features

- Add Pokémon by name or Pokédex ID
- Automatically retrieve Pokémon information through PokéAPI
- Support single-type and dual-type Pokémon
- Retrieve Pokémon height and weight
- Track shiny status
- Remove Pokémon by name or Pokédex ID
- Search collections by name, type, Pokédex ID, and shiny status
- View the entire collection
- Prevent duplicate entries using Pokémon IDs
- Save and load collection data using JSON
- Handle invalid inputs, HTTP errors, connection failures, and request timeouts
- Migrate legacy JSON collection data
- Interactive command-line interface

## Technologies

**Currently implemented:**
- Python 3
- JSON
- PokéAPI
- Requests

**Planned:**
- SQLite
- SQL
- Flask
- HTML/CSS
- pytest

## Project Structure

```text
pokellect-collection-manager/
├── main.py
├── pokeapi.py
├── api_test.py
├── migrate_collection.py
├── requirements.txt
├── .gitignore
└── README.md
```

| File | Purpose |
|---|---|
| `main.py` | Command-line interface and collection management |
| `pokeapi.py` | Reusable API retrieval, data processing, and error handling |
| `api_test.py` | Independent testing of PokéAPI functionality |
| `migrate_collection.py` | Migration of legacy collection data |
| `requirements.txt` | External Python dependencies |

## Getting Started

### Requirements

- Python 3
- pip
- Internet connection for retrieving Pokémon data

### Installation

Clone the repository and navigate to the project directory.

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
python3 -m pip install -r requirements.txt
```

### Running the Application

```bash
python3 main.py
```

Collection data is automatically saved locally to `collection.json`.

### Legacy Data Migration

Users with collection data from the original application can migrate their existing records using:

```bash
python3 migrate_collection.py
```

The migration script retrieves updated Pokémon information, preserves shiny status, and saves migrated records to `collection_v2.json` without overwriting the original collection.

Back up your original collection and verify the migrated data before replacing `collection.json`.

## Development Roadmap

- [x] Command-line interface
- [x] Collection management
- [x] Persistent JSON storage
- [x] PokéAPI integration
- [x] Modular API architecture
- [x] HTTP and network error handling
- [x] Legacy JSON data migration
- [x] Manual regression testing
- [ ] SQLite database integration
- [ ] Support for multiple simultaneous collections
- [ ] Support for multiple Pokémon of the same species
- [ ] Specialized collection and challenge tracking
- [ ] Collection analytics
- [ ] Web interface
- [ ] Automated testing
- [ ] Application deployment

## Long-Term Vision

Pokéllect aims to become a comprehensive Pokémon management tool for:

- Pokémon collectors
- Pokédex completionists
- Shiny hunters
- Pokémon breeders
- Nuzlocke runners

Future development will focus on supporting multiple collections and challenge runs, tracking individual Pokémon, and providing collection statistics through a user-friendly web interface.

## Project Purpose

I am developing Pokéllect as part of my transition from biology into software and AI engineering.

The project serves as a practical, hands-on exploration of software engineering principles, including:

- Application architecture
- Modular programming and separation of concerns
- REST API integration
- Data transformation
- Error handling and input validation
- Persistent storage and data migration
- Software testing and debugging
- Version control
- Full-stack development

Pokéllect is being developed incrementally, with each milestone introducing new technologies, architectural improvements, and software engineering concepts.

## Acknowledgments

Pokémon reference data is provided by PokéAPI.

Pokéllect is an independent, unofficial project and is not affiliated with Nintendo, Game Freak, or The Pokémon Company.