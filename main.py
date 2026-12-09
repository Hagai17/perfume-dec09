import os

ENTRY = (
    "Inspired-by Madam Moiselle: 27ml ethanol + drops "
    "orange/mandarin/bergamot/orange-blossom 6/5/6/4; "
    "Turkish-rose/jasmine/ylang-ylang/mimosa 7/6/3/3; "
    "patchouli/white-musk/vanilla/vetiver/tonka/opoponax 6/4/3/1/2/1. "
    "Dark 4wk, shake daily. Patch-test; flammable, avoid eyes/children."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
