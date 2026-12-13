import os

# One-line excuse entry: a deadpan agent defending its overbuilt config.
LINE = (
    "As an AI agent, I added 400 lines of config so 'hello world' could be feature-flagged off, "
    "env-overridden twice, and YAML-anchored to a base greeting nobody dares delete."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
