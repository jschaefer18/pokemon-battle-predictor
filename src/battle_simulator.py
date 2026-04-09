import random
import pandas as pd

TYPE_CHART = {
    "normal": {"rock": 0.5, "ghost": 0.0},
    "fire": {"fire": 0.5, "water": 0.5, "grass": 2.0, "ice": 2.0, "bug": 2.0, "rock": 0.5, "dragon": 0.5},
    "water": {"fire": 2.0, "water": 0.5, "grass": 0.5, "ground": 2.0, "rock": 2.0, "dragon": 0.5},
    "electric": {"water": 2.0, "electric": 0.5, "grass": 0.5, "ground": 0.0, "flying": 2.0, "dragon": 0.5},
    "grass": {"fire": 0.5, "water": 2.0, "grass": 0.5, "poison": 0.5, "ground": 2.0, "flying": 0.5, "bug": 0.5, "rock": 2.0, "dragon": 0.5},
    "ice": {"water": 0.5, "grass": 2.0, "ice": 0.5, "ground": 2.0, "flying": 2.0, "dragon": 2.0},
    "fighting": {"normal": 2.0, "ice": 2.0, "poison": 0.5, "flying": 0.5, "psychic": 0.5, "bug": 0.5, "rock": 2.0, "ghost": 0.0},
    "poison": {"grass": 2.0, "poison": 0.5, "ground": 0.5, "rock": 0.5, "ghost": 0.5},
    "ground": {"fire": 2.0, "electric": 2.0, "grass": 0.5, "poison": 2.0, "flying": 0.0, "bug": 0.5, "rock": 2.0},
    "flying": {"electric": 0.5, "grass": 2.0, "fighting": 2.0, "bug": 2.0, "rock": 0.5},
    "psychic": {"fighting": 2.0, "poison": 2.0, "psychic": 0.5},
    "bug": {"fire": 0.5, "grass": 2.0, "fighting": 0.5, "poison": 2.0, "flying": 0.5, "psychic": 2.0, "ghost": 0.5},
    "rock": {"fire": 2.0, "ice": 2.0, "fighting": 0.5, "ground": 0.5, "flying": 2.0, "bug": 2.0},
    "ghost": {"normal": 0.0, "psychic": 0.0, "ghost": 2.0},
    "dragon": {"dragon": 2.0},
}

SPECIAL_TYPES = {"fire", "water", "electric", "grass", "ice", "psychic", "dragon"}


def safe_type(value):
    if pd.isna(value):
        return None
    return str(value).lower()


def get_type_multiplier(attack_type, defend_type1, defend_type2):
    if attack_type is None:
        return 1.0

    multiplier = 1.0
    for defend_type in [defend_type1, defend_type2]:
        if defend_type is None:
            continue
        multiplier *= TYPE_CHART.get(attack_type, {}).get(defend_type, 1.0)

    return multiplier


def get_attack_types(pokemon):
    return [t for t in [safe_type(pokemon["type1"]), safe_type(pokemon["type2"])] if t is not None]


def calculate_move_damage(attacker, defender, attack_type):
    defend_type1 = safe_type(defender["type1"])
    defend_type2 = safe_type(defender["type2"])

    if attack_type in SPECIAL_TYPES:
        attack_stat = float(attacker["sp_attack"])
        defense_stat = float(defender["sp_defense"])
    else:
        attack_stat = float(attacker["attack"])
        defense_stat = float(defender["defense"])

    base_power = 80.0
    stab = 1.5 if attack_type in get_attack_types(attacker) else 1.0
    type_effect = get_type_multiplier(attack_type, defend_type1, defend_type2)
    rand = random.uniform(0.85, 1.0)

    damage = base_power * (attack_stat / max(defense_stat, 1.0)) * stab * type_effect * rand / 10.0
    return damage, type_effect


def choose_best_attack(attacker, defender):
    best_damage = -1.0
    best_type = None

    for attack_type in get_attack_types(attacker):
        damage, _ = calculate_move_damage(attacker, defender, attack_type)
        if damage > best_damage:
            best_damage = damage
            best_type = attack_type

    return best_type, best_damage


def simulate_battle(p1, p2, max_turns=100):
    hp1 = float(p1["hp"])
    hp2 = float(p2["hp"])

    if float(p1["speed"]) >= float(p2["speed"]):
        first, second = p1, p2
        first_hp, second_hp = hp1, hp2
    else:
        first, second = p2, p1
        first_hp, second_hp = hp2, hp1

    for _ in range(max_turns):
        first_attack_type, first_damage = choose_best_attack(first, second)

        # avoid 0-damage endless loops
        if first_damage <= 0:
            first_damage = 1.0

        second_hp -= first_damage
        if second_hp <= 0:
            return 1 if int(first["id"]) == int(p1["id"]) else 0

        second_attack_type, second_damage = choose_best_attack(second, first)

        if second_damage <= 0:
            second_damage = 1.0

        first_hp -= second_damage
        if first_hp <= 0:
            return 1 if int(second["id"]) == int(p1["id"]) else 0

    # if battle reaches max turns, winner is whoever has more HP left
    if first_hp > second_hp:
        return 1 if int(first["id"]) == int(p1["id"]) else 0
    else:
        return 1 if int(second["id"]) == int(p1["id"]) else 0