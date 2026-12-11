"""baccarat-rouge-recipe - a make.fun entry.

Running this program writes the entry text to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# The published architecture: saffron and jasmine on top,
# amberwood and ambergris in the heart, fir balsam, cedar,
# sugar cane, ambroxan and oakmoss underneath.
# The sweet amber glow is the signature, so ethyl maltol stands
# in for the sugar-cane facet and ambroxan carries the mineral
# warmth; proportions are drops for a 10 ml test batch.
# Order: base materials first, heart second, top last, then
# dilution to about 20 percent and a long maceration.
LINE = "Baccarat Rouge 540-inspired home blend (10 ml test batch). Materials: ambroxan 10% solution 26 drops, ethyl maltol 10% 10 drops, oakmoss absolute 10% 4 drops, Virginia cedarwood oil 6 drops, fir balsam absolute 10% 5 drops, ambergris tincture or synthetic amber 8 drops, hedione 12 drops, jasmine absolute 10% 8 drops, saffron tincture 6 drops, perfumer's alcohol 8 ml. Method: combine ambroxan, ethyl maltol, oakmoss, cedar and fir balsam first; add amber, hedione and jasmine; saffron last. Top up with alcohol to 10 ml (about 20% concentrate, extrait strength). Macerate 3 weeks in the dark, shaking every few days, then rest 1 week. Apply one spray to pulse points; store upright away from sunlight. Patch-test first; alcohol is flammable, mix with ventilation away from flames."


MAX_CHARS = 1000  # the competition gate: entry.txt must be 1..1000 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry text violates the gate: must be 1..1000 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
