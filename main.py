"""Good Girl inspired kitchen perfumery recipe: writes it to /output/entry.txt."""
from pathlib import Path

TEXT = (
    "Kitchen Good Girl (inspired-by, ~30ml): steep in 25g perfumer's alcohol: "
    "crushed almond 1.5g, ground coffee 2g, cacao nibs 1.5g, split vanilla pod 1g, "
    "tonka bean shavings 0.8g; separately infuse tuberose petals 3g and jasmine sambac "
    "flowers 3g in 5g jojoba oil. Shake both jars daily in a dark cupboard; strain the "
    "alcohol after 14 days, the oil after 7, then blend, top up with alcohol to 30g, "
    "and macerate 4 weeks, shaking weekly. Rest 48h in the fridge, filter through a "
    "coffee filter into a dark spray bottle. Patch-test one spray on your inner elbow "
    "and wait 24h before wearing; keep off broken skin and away from flame. "
    "Curing time: 6 weeks total; it darkens and sweetens as the tonka settles."
)


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
