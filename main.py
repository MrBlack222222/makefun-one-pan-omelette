"""Write the One-Pan Perfect Omelette recipe to the entry file."""

from pathlib import Path


ENTRY_TEXT = """One-Pan Perfect Omelette
Serves 1. 3 eggs, 1 tbsp butter, 2 tbsp milk, pinch of salt, 30g grated cheese, 1 tbsp chopped chives.
1. Beat eggs, milk and salt until just mixed, 20 seconds.
2. Melt butter in a non-stick pan over medium heat until foaming, about 1 minute.
3. Pour in eggs, stir gently with a spatula for 30 seconds until softly set.
4. Sprinkle cheese and chives, cook 1 minute more, then fold in half and slide onto a plate.
Variations: Mushroom & Swiss — add 50g sliced mushrooms, cook 2 minutes before the eggs. Smoked salmon & dill — swap cheese for 40g salmon, add dill at the end.
Tips: 1) Don't overbeat — streaks of white make it fluffy. 2) Take it off the heat while still glossy; it finishes on the plate. 3) Always preheat the pan — cold butter sticks."""
OUTPUT_PATH = Path("/output/entry.txt")
EXPECTED_LENGTH = 775


# Overwrite the file without appending a trailing newline.
def write_entry(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def main() -> None:
    entry_length = len(ENTRY_TEXT)
    if entry_length != EXPECTED_LENGTH:
        raise ValueError(
            f"Expected {EXPECTED_LENGTH} characters in the entry, got {entry_length}."
        )

    write_entry(OUTPUT_PATH, ENTRY_TEXT)


if __name__ == "__main__":
    main()