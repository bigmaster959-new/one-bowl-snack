"""One bowl, five minutes: a high-protein snack worth craving."""

import os

# The whole recipe in one line: eggs and yogurt carry the protein,
# leftover rice makes it a bowl, chili crisp makes it irresistible.
RECIPE = (
    "5-min protein bowl: microwave 2 beaten eggs + spinach 90 sec, "
    "fold into leftover rice, top with Greek yogurt, chili crisp, "
    "soy and crushed peanuts. Creamy, spicy, ~35g protein."
)

CHAR_LIMIT = 180


def check_recipe(text):
    """Refuse to serve anything the gate would turn away."""
    if not text.strip():
        raise ValueError("recipe is empty")
    if len(text) > CHAR_LIMIT:
        raise ValueError(f"recipe is {len(text)} chars, over {CHAR_LIMIT}")
    return text


def serve(text):
    """Write the entry where the scorer reads it, and echo it too."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


def main():
    serve(check_recipe(RECIPE))


if __name__ == "__main__":
    main()
