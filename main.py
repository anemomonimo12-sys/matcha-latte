import os

ENTRY = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 60g water, 170g cold milk, 10g sugar syrup, ice.
1. Sift matcha into a bowl. Whisk in 20g of the water to a smooth paste, add the rest, then whisk in a fast W motion for 20 seconds until finely frothy.
2. Fill a tall glass with ice, add the milk and syrup, and stir.
3. Slowly pour the matcha over the ice so it layers on top; stir before drinking.
Tip: use 75°C (167°F) water—above 80°C matcha turns bitter, so never use boiling water."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
