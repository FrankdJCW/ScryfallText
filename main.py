import requests

EXCLUDED_NAMES = {"Mountain", "Swamp", "Plains", "Island", "Forest"}

def is_excluded(card_name):
    if card_name.startswith("Snow-Covered"):
        return True
    if card_name in EXCLUDED_NAMES:
        return True
    return False


def load_properties(filename):
    props = {}
    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                key, value = line.split("=", 1)
                props[key.strip()] = value.strip()
    return props


def fetch_all_cards(set_code, rarity):
    url = f"https://api.scryfall.com/cards/search?q=set:{set_code}+rarity:{rarity}"
    cards = []

    while url:
        print(f"Fetching {rarity} cards from set {set_code}...")
        resp = requests.get(url)
        resp.raise_for_status()
        data = resp.json()

        cards.extend(card["name"] for card in data["data"])

        url = data.get("next_page") if data.get("has_more") else None

    return cards


def main():
    props = load_properties("config.properties")
    set_codes = [s.strip() for s in props.get("set_codes", "").split(",") if s.strip()]
    rarities = [r.strip() for r in props.get("rarities", "").split(",") if r.strip()]
    output_file = props.get("output_file", "cards.txt")
    arena_mode = props.get("arena", "N").upper() == "Y"

    if not set_codes or not rarities:
        raise ValueError("Both 'set_codes' and 'rarities' must be specified in config.properties")

    all_cards = []
    for set_code in set_codes:
        for rarity in rarities:
            all_cards.extend(fetch_all_cards(set_code, rarity))

    seen = set()
    unique_cards = []

    all_cards = [c for c in all_cards if not is_excluded(c)]
    for card in all_cards:
        if card not in seen:
            seen.add(card)
            unique_cards.append(card)

    with open(output_file, "w", encoding="utf-8") as f:
        if arena_mode:
            f.write("Deck\n")
            for name in unique_cards:
                f.write(f"4 {name}\n")
        else:
            for name in unique_cards:
                f.write(name + "\n")

    print(f"✅ Saved {len(unique_cards)} unique cards to {output_file}")


if __name__ == "__main__":
    main()
