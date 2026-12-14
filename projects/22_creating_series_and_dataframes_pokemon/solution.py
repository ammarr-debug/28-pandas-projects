from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import pandas as pd
from common.data_utils import heading

heading("Project 22 — Creating Series and DataFrames: Pokémon")
raw_data = {
    "name": ["Bulbasaur", "Charmander", "Squirtle", "Caterpie", "Weedle", "Pidgey", "Rattata"],
    "type": ["Grass", "Fire", "Water", "Bug", "Bug", "Flying", "Normal"],
    "hp": [45, 39, 44, 45, 40, 40, 30],
    "evolution": [1, 1, 1, 2, 2, 2, 2],
    "pokedex": [1, 4, 7, 10, 13, 16, 19],
}
pokemon = pd.DataFrame(raw_data)
pokemon = pokemon[["name", "type", "hp", "evolution", "pokedex"]]
pokemon["place"] = ["Forest", "Volcano", "Lake", "Garden", "Meadow", "Sky", "Grassland"]
print("Pokémon DataFrame:\n", pokemon)
print("\nColumn data types:\n", pokemon.dtypes)
print("\nBonus: average HP by type:\n", pokemon.groupby("type")["hp"].mean())
