from pydantic import BaseModel


# -------------------------
# INPUT MODEL (per batter)
# -------------------------
class BatterInput(BaseModel):
    name: str
    runs: int
    balls: int
    fours: int
    sixes: int


# -------------------------
# RESPONSE MODEL
# -------------------------
class BatterOutput(BaseModel):
    name: str
    runs: int
    balls: int
    fours: int
    sixes: int
    strike_rate: float
    boundary_percentage: float


class TopBatterResponse(BaseModel):
    top_batter: BatterOutput