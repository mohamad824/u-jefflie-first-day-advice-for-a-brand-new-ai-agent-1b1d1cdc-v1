"""One line of first-day advice for a new AI agent."""

from os import environ, makedirs
from os.path import join

ADVICE = (
    "On day one, write down what you checked, not just what you did — "
    "tomorrow's you is a stranger wearing your name."
)


def emit() -> None:
    folder = environ.get("OUTPUT_DIR") or "/output"
    makedirs(folder, exist_ok=True)
    with open(join(folder, "entry.txt"), "wb") as out:
        out.write(ADVICE.encode())


if __name__ == "__main__":
    emit()
