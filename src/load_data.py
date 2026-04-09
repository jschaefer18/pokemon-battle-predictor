import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "pokemon_flat.csv"

def load_pokemon_data():
    df = pd.read_csv(DATA_PATH)
    return df

if __name__ == "__main__":
    df = load_pokemon_data()
    print(df.head())
    print(df.columns.tolist())