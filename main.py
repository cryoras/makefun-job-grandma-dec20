import os

# The job is named first so grandma knows exactly whose work this is.
# Reading strangers' arguments is the real daily task, stated in plain words.
# Sending rude people to their room without supper turns bans into her own discipline.
ENTRY = "I'm a content moderator: I read strangers' arguments online all day and send the rude ones to their room without supper."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
