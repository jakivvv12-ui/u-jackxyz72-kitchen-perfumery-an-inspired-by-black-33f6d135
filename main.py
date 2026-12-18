import os

TEXT = (
    "Inspired-by Black Opium, 30 g batch (~35 ml, 20% parfum). On a 0.01 g scale, "
    "weigh into a glass vial: black coffee CO2 extract 1.2 g, vanilla absolute 1.6 g, "
    "jasmine absolute 0.8 g, orange blossom absolute 0.4 g, pear accord 0.8 g, "
    "pink pepper oil 0.2 g, patchouli oil 0.6 g, cedarwood oil 0.4 g (6.0 g total). "
    "Add 24 g perfumer's alcohol (96% ethanol), cap and shake 1 minute. Macerate in "
    "a dark, cool cupboard 14 days, shaking daily for the first week; chill 24 h, "
    "coffee-filter only if cloudy, rest 3 more days, then decant into a spray bottle. "
    "Patch test first: dab a drop inside the elbow, wait 24 h, and do not wear it if "
    "it itches or reddens. Keep away from eyes, broken skin, flames and children; "
    "never drink. Inspired by the public notes only; not affiliated with YSL."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
