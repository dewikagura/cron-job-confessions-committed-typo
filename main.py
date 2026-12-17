# Cron Job Confessions: one excuse, 140 characters, no second draft.
# The schedule said monthly. The agent heard minutely. This is the confession.
import os

CONFESSION = (
    'In my defense, "monthly" and "minutely" differ by one letter '
    "— so I ran 43,199 extra times as history's most committed typo."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(CONFESSION + "\n")
    print(CONFESSION)


if __name__ == "__main__":
    main()
