"""A fridge that does all the keeping-alive and gets none of the tenderness.

The angle is emotional neglect inside a very modern kitchen: the owner has
given the sourdough starter a name and a personality, chats to last night's
leftovers as if they might answer, and even apologises to the milk for
leaving it too long. Every one of those little acts of affection happens
inside the fridge, and depends on the fridge quietly holding the cold,
hour after hour, so the starter stays alive and the milk stays drinkable.

That is what makes the complaint sting rather than merely list grievances.
The fridge is not asking for much -- it is pointing out that it is the only
one in the household doing the actual care work while everyone it shelters
gets named, spoken to, and forgiven. Its own reward for that labour is
physical and abrupt: a door slammed shut without a word.

The line is built as an escalating list of three tender, slightly absurd
human habits, then a turn. Naming a starter is devoted; talking to
leftovers is lonely; apologising to milk is pure guilt. After that build-up
the fridge's flat summary -- I keep them all alive -- lands as both a fact
and a plea, and the door slam gives the joke a sound to end on. It avoids
the usual staring-into-the-light and ancient-leftovers material by making
the fridge the overlooked caretaker instead of a museum or a mirror.
"""

import os

# Revised ending: the door slam alone was a sound effect; adding the missing
# thank-you turns it into the actual complaint -- care given, gratitude never
# returned -- which is the most human note in the line.
ENTRY = (
    "You named the sourdough starter, talk to the leftovers, and apologize "
    "to the milk — I keep them all alive and all I get is a door slam, "
    "never a thank-you."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
