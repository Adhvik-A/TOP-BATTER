from fastapi import FastAPI
from schemas import BatterInput, TopBatterResponse
import services
from typing import List

app = FastAPI(title="Top Batter API")


# -------------------------
# INPUT: LIST OF BATTERS
# -------------------------
@app.post("/top-batter", response_model=TopBatterResponse)
def top_batter(batters: List[BatterInput]):

    batters_dict = [b.dict() for b in batters]

    top = services.get_top_batter(batters_dict)

    return {"top_batter": top}