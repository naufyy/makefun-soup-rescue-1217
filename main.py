import os

ENTRY = """1. Ladle 1 litre of soup into a freezer box; label it salty stock for later grains.
2. Replace it with 1 litre hot water.
3. Add 1 diced carrot, 1 diced potato and 100 g frozen peas.
4. Simmer 12 minutes until tender.
5. Finish with 1 tsp vinegar and 1 tbsp butter or oil; taste, and if still salty stir in 250 ml more hot water and simmer 2 minutes.
Why it works: removing a third of the salty liquid and replacing it with water cuts the salt by about a third, and nothing is thrown away.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
