"""Write the four-line game pitch entry, deterministically."""

import os

LINES = [
    "Name: Tidepost",
    "Hook: You are the only post carrier in a village that floods at dawn and dusk, delivering parcels whose strange quirks turn every dry street into a puzzle.",
    "Core loop: Grab a parcel, read its quirk, then sprint, wade or row against the rising tide: keep the wedding cake dry, dunk the seed-pod, outrun the singing kettle's cats, and claim bridges before lanes vanish.",
    "Why replay: Moon phase redraws which lanes flood, three parcel quirks combine each ninety-second run, and after each delivery you draft one tool: stilts, a paper boat or a tide-bell. Stamps unlock new districts, boats and parcel types, while a daily moon-seed and your best-route ghost beg one cleaner run.",
]


def main() -> None:
    text = "\n".join(LINES) + "\n"
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        target = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
