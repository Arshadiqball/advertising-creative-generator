"""Generate a small set of ad variations from an approved offer."""
from __future__ import annotations

ANGLES = ("save time", "show the price", "name the audience")
BANNED = ("guaranteed", "cure", "#1")

def variations(product: str, offer: str, count: int = 3) -> list[dict]:
    if not product.strip() or not offer.strip():
        raise ValueError("product and offer are required")
    if not 1 <= count <= 6:
        raise ValueError("count must be from 1 to 6")
    lowered = offer.lower()
    if any(word in lowered for word in BANNED):
        raise ValueError("offer contains a banned claim")
    rows = []
    for index in range(count):
        angle = ANGLES[index % len(ANGLES)]
        rows.append({"headline": f"{product}: {offer} ({angle})", "visual": angle, "cta": "Request a quote"})
    return rows

def main() -> None:
    print(variations("Parking", "Short transfer", 2)[1]["visual"])

if __name__ == "__main__":
    main()
