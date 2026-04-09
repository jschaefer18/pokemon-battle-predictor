import pandas as pd
from battle_simulator import simulate_battle, choose_best_attack, safe_type, get_type_multiplier

DATA_PATH = "data/pokemon_flat.csv"
OUTPUT_PATH = "data/battle_results.csv"


def best_type_multiplier(attacker, defender):
    best_mult = 1.0

    defender_type1 = safe_type(defender["type1"])
    defender_type2 = safe_type(defender["type2"])

    attacker_types = [safe_type(attacker["type1"]), safe_type(attacker["type2"])]
    attacker_types = [t for t in attacker_types if t is not None]

    for attack_type in attacker_types:
        mult = get_type_multiplier(attack_type, defender_type1, defender_type2)
        if mult > best_mult:
            best_mult = mult

    return best_mult


def generate_battles(num_battles=5000):
    df = pd.read_csv(DATA_PATH)
    rows = []

    while len(rows) < num_battles:
        p1 = df.sample(1).iloc[0]
        p2 = df.sample(1).iloc[0]

        if int(p1["id"]) == int(p2["id"]):
            continue

        winner = simulate_battle(p1, p2)

        row = {
            "p1_id": int(p1["id"]),
            "p2_id": int(p2["id"]),
            "hp_diff": p1["hp"] - p2["hp"],
            "attack_diff": p1["attack"] - p2["attack"],
            "defense_diff": p1["defense"] - p2["defense"],
            "sp_attack_diff": p1["sp_attack"] - p2["sp_attack"],
            "sp_defense_diff": p1["sp_defense"] - p2["sp_defense"],
            "speed_diff": p1["speed"] - p2["speed"],
            "base_exp_diff": p1["base_experience"] - p2["base_experience"],
            "p1_best_type_multiplier": best_type_multiplier(p1, p2),
            "p2_best_type_multiplier": best_type_multiplier(p2, p1),
            "winner": winner
        }

        rows.append(row)

        if len(rows) % 1000 == 0:
            print(f"Generated {len(rows)} battles...")

    battle_df = pd.DataFrame(rows)
    battle_df.to_csv(OUTPUT_PATH, index=False)
    print(f"Generated {len(battle_df)} battles -> {OUTPUT_PATH}")


if __name__ == "__main__":
    generate_battles(5000)