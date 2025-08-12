# Scryfall Card Fetcher

Fetch Magic: The Gathering card names from the [Scryfall API](https://scryfall.com/docs/api) by set code and rarity, and export them to a text file.

## Features
- Supports multiple set codes and rarities.
- Removes duplicates.
- Optional **Arena mode** for MTG Arena deck import.

## Requirements
- Python 3.7+
- `requests` library (`pip install requests`)

## Configuration
Edit `config.properties`:
```properties
set_codes=khm,neo,eoe
rarities=uncommon,common
output_file=cards.txt
arena=Y
```
- `arena=Y` → Adds "Deck" at top and prefixes each card with `4 `.
- `arena=N` → Outputs only card names.

## Usage
```bash
python fetch_scryfall_cards.py
```

## Example Output
**Arena mode (arena=Y)**
```
Deck
4 Alrund's Epiphany
4 Goldspan Dragon
...
```

**Normal mode (arena=N)**
```
Alrund's Epiphany
Goldspan Dragon
...
```
