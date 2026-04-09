import pandas as pd
from pathlib import Path
from plotnine import *

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "outputs" / "charts"

RANKINGS_PATH = DATA_DIR / "pokemon_rankings.csv"
BATTLE_RESULTS_PATH = DATA_DIR / "battle_results.csv"
FEATURE_IMPORTANCE_PATH = DATA_DIR / "feature_importance.csv"


def ensure_output_dir():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def base_theme():
    return theme_minimal() + theme(
        panel_background=element_rect(fill="#F7F3E9"),
        plot_background=element_rect(fill="#F7F3E9"),
        panel_grid_minor=element_blank()
    )


def make_top_10_chart():
    rank_df = pd.read_csv(RANKINGS_PATH)
    top10 = rank_df.head(10).copy()
    top10 = top10.sort_values("win_rate", ascending=True)
    top10["name"] = pd.Categorical(top10["name"], categories=top10["name"], ordered=True)

    chart = (
        ggplot(top10, aes(x="name", y="win_rate"))
        + geom_col(fill="steelblue", color="black", alpha=0.9)
        + coord_flip()
        + labs(
            title="Top 10 Strongest Pokémon by Simulated Win Rate",
            x="Pokémon",
            y="Win Rate"
        )
        + base_theme()
    )

    chart.save(OUTPUT_DIR / "top_10_pokemon_winrate.png", width=10, height=6, dpi=300)


def make_feature_importance_chart():
    fi_df = pd.read_csv(FEATURE_IMPORTANCE_PATH)
    fi_df = fi_df.sort_values("importance", ascending=True).copy()
    fi_df["feature"] = pd.Categorical(fi_df["feature"], categories=fi_df["feature"], ordered=True)

    chart = (
        ggplot(fi_df, aes(x="feature", y="importance"))
        + geom_col(fill="firebrick", color="black", alpha=0.9)
        + coord_flip()
        + labs(
            title="Which Features Matter Most in Predicting Battle Winners?",
            x="Feature",
            y="Importance"
        )
        + base_theme()
    )

    chart.save(OUTPUT_DIR / "feature_importance.png", width=10, height=6, dpi=300)


def make_winner_distribution_chart():
    battle_df = pd.read_csv(BATTLE_RESULTS_PATH)

    winner_df = (
        battle_df["winner"]
        .value_counts(normalize=True)
        .rename_axis("winner")
        .reset_index(name="proportion")
    )

    winner_df["winner_label"] = winner_df["winner"].map({
        0: "Pokémon B Wins",
        1: "Pokémon A Wins"
    })

    chart = (
        ggplot(winner_df, aes(x="winner_label", y="proportion"))
        + geom_col(fill="darkgreen", color="black", alpha=0.9)
        + geom_text(
            aes(label=winner_df["proportion"].round(3)),
            va='bottom'
        )
        + labs(
            title="Are Simulated Battle Outcomes Balanced?",
            x="Battle Outcome",
            y="Proportion"
        )
        + base_theme()
    )

    chart.save(OUTPUT_DIR / "winner_distribution.png", width=8, height=5, dpi=300)


def make_type_winrate_chart():
    rank_df = pd.read_csv(RANKINGS_PATH)
    pokemon_df = pd.read_csv(DATA_DIR / "pokemon_flat.csv")

    type_df = pokemon_df[["name", "type1"]].merge(rank_df, on="name", how="inner")

    avg_type_winrate = (
        type_df.groupby("type1", as_index=False)["win_rate"]
        .mean()
        .sort_values("win_rate", ascending=True)
    )

    avg_type_winrate["type1"] = pd.Categorical(
        avg_type_winrate["type1"],
        categories=avg_type_winrate["type1"],
        ordered=True
    )

    chart = (
        ggplot(avg_type_winrate, aes(x="type1", y="win_rate"))
        + geom_col(fill="darkorange", color="black", alpha=0.9)
        + coord_flip()
        + labs(
            title="Which Primary Pokémon Types Perform Best on Average?",
            x="Primary Type",
            y="Average Win Rate"
        )
        + base_theme()
    )

    chart.save(OUTPUT_DIR / "average_winrate_by_type.png", width=10, height=6, dpi=300)


def main():
    ensure_output_dir()
    make_top_10_chart()
    make_feature_importance_chart()
    make_winner_distribution_chart()
    make_type_winrate_chart()
    print(f"Charts saved to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()