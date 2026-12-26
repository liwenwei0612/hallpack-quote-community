"""Synthetic teaching model. No price sheets, business rates or network access."""
from math import ceil
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class Spec(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    product: Literal["Sleeve", "Tube", "Three-piece"]
    paper: Literal["Kraft", "Coated"]
    finish: Literal["Plain", "Print", "Foil"]
    zone: Literal["A", "B", "C"]
    diameter: int = Field(ge=10, le=250)
    height: int = Field(ge=10, le=500)
    quantity: int = Field(ge=1, le=100000)


def calculate(s: Spec):
    # All amounts are fictional integer points, not currency.
    parts = ["Sleeve", "Tube", "Three-piece"].index(s.product) + 1
    surface = ceil(s.diameter * s.height / 10000)
    unit = parts + surface + (s.paper == "Coated") + ["Plain", "Print", "Foil"].index(s.finish)
    production = 100 + s.quantity * unit
    fit = 500 // s.diameter
    layers = 500 // s.height
    capacity = fit * fit * layers
    full, tail = divmod(s.quantity, capacity)
    boxes = full + bool(tail)
    tail_layers = ceil(tail / (fit * fit))
    volume = (full * layers + tail_layers) * s.height * 500**2
    freight = boxes * (1 + "ABC".index(s.zone)) * 10
    return dict(production=production, freight=freight, total=production + freight,
                capacity=capacity, full=full, tail=tail, boxes=boxes,
                tail_height=tail_layers * s.height, cbm=volume / 1e9)
