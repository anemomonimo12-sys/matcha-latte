import os

ENTRY = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 50g water, 180g cold milk, 12g honey or sugar syrup, ice.
1. Sift matcha into a bowl. Add water and whisk in a fast W motion 20 seconds, until frothy with no clumps.
2. Fill a glass with ice. Add milk and sweetener; stir once.
3. Pour matcha slowly over the back of a spoon to layer it on top. Stir before drinking.
Tip: whisk with 75°C water, never boiling—hotter water makes matcha bitter."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
