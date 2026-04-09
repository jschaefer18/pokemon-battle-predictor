import pandas as pd
from battle_simulator import simulate_battle

DATA_PATH = "data/pokemon_flat.csv"


def rank_pokemon(num_battles_per_pokemon=50):
    df = pd.read_csv(DATA_PATH)

    results = []

    for _, p1 in df.iterrows():
        wins = 0
        battles = 0

        for _ in range(num_battles_per_pokemon):
            p2 = df.sample(1).iloc[0]

            if p1["id"] == p2["id"]:
                continue

            result = simulate_battle(p1, p2)

            if result == 1:
                wins += 1

            battles += 1

        win_rate = wins / battles if battles > 0 else 0

        results.append({
            "name": p1["name"],
            "win_rate": win_rate
        })

    rank_df = pd.DataFrame(results)
    rank_df = rank_df.sort_values("win_rate", ascending=False)

    print("\nTop 10 Pokémon:")
    print(rank_df.head(10))

    rank_df.to_csv("data/pokemon_rankings.csv", index=False)

    return rank_df


if __name__ == "__main__":
    rank_pokemon()
