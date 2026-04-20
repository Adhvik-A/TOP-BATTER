from typing import List


# -------------------------
# CALCULATE STATS
# -------------------------
def calculate_stats(batter):
    runs = batter["runs"]
    balls = batter["balls"]
    fours = batter["fours"]
    sixes = batter["sixes"]

    strike_rate = (runs / balls) * 100 if balls else 0
    boundary_runs = (fours * 4) + (sixes * 6)
    boundary_percentage = (boundary_runs / runs) * 100 if runs else 0

    return {
        "name": batter["name"],
        "runs": runs,
        "balls": balls,
        "fours": fours,
        "sixes": sixes,
        "strike_rate": round(strike_rate, 2),
        "boundary_percentage": round(boundary_percentage, 2)
    }


# -------------------------
# FIND TOP BATTER
# -------------------------
def get_top_batter(batters: List[dict]):
    enriched = []

    for b in batters:
        stats = calculate_stats(b)
        score = stats["runs"] + (stats["strike_rate"] * 0.5)
        stats["score"] = score
        enriched.append(stats)

    top = max(enriched, key=lambda x: x["score"])

    return top