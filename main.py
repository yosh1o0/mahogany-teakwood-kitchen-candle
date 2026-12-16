import os
from pathlib import Path

ENTRY = """Mahogany Teakwood, an original inspired-by kitchen candle
(250 ml jar, about 75 mm across)

You need: 200 g soy wax flakes, 16 g fragrance blend (8% load),
one CD-12 cotton wick with sticker, a heatproof pouring jug.

Blend the 16 g from the public notes: rich mahogany 6 g, black
teakwood 5 g, dark oak 3 g, frosted lavender 2 g. The woods lead;
lavender is just the cool lift on top, never soapy.

1. Stick the wick dead centre in the jar; hold it straight with a
pencil laid across the rim.
2. Melt the wax in the jug set in a pan of simmering water (bain-marie,
never direct heat) to 75 C. Take it off the heat.
3. At 60 C stir in the fragrance slowly for 2 full minutes.
4. Pour at about 55 C, slowly down the wick. Leave undisturbed
24 hours, then lid it.
5. Cure 10-14 days before the first burn; soy needs the wait for
the woods to come through.

Burn safety: trim the wick to 5 mm before every burn, burn at most
4 hours at a time on a heatproof surface, and never leave it lit
unattended or near curtains.
"""


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
