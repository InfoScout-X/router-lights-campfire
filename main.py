"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Gate: /output/entry.txt, UTF-8, 1-240 characters, one sentence.
"""

import os

ENTRY = (
    "When the Wi-Fi dies completely, I will unplug the router, stare at its lights "
    "like a campfire, and finally learn my neighbors' names by knocking to ask if theirs is down too."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
