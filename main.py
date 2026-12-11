import os
from pathlib import Path

TEXT = (
    "Baccarat Rouge 540, home version (original inspired-by blend; "
    "concentrate = 100 drops, about 2 ml. Aroma chemicals: Pell Wall "
    "or Perfumer's Apprentice; naturals: a good essential-oil shop):\n"
    "Base first, in a glass vial: ambroxan 10% in perfumer's alcohol "
    "28 drops, Hedione 22, ethyl maltol 10% 12, Atlas cedarwood 8, "
    "fir balsam absolute 10% 6, oakmoss substitute (evernyl) 10% 4. "
    "That is the amberwood/ambergris glow over cedar, fir and moss.\n"
    "Then heart/top: jasmine absolute 10% 10 drops, safraleine "
    "(saffron accord) 10% 6, benzyl salicylate 4: saffron-jasmine "
    "sparkle, sugar-cane sweetness from the ethyl maltol.\n"
    "Swirl, cap, rest 48 hours. Add perfumer's alcohol to 10 ml "
    "total (about 8 ml): a 20% parfum spray. Macerate dark and cool "
    "3 weeks, shaking daily the first week. Test on a blotter; nudge "
    "safraleine or ethyl maltol by 2 drops next batch if needed.\n"
    "Wear 2 sprays on pulse points, do not rub. Store upright, dark, "
    "away from heat; use within 12 months. Patch-test; avoid broken skin."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
