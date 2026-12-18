import os

TEXT = (
    "1. Off the heat, lid on, rest 5 minutes; never stir. "
    "2. Spoon top rice in shallow strokes into a warm, dry bowl, "
    "leaving the last inch as a bodyguard over the crust. "
    "3. Spread wide, fork-fluff, tent a damp towel 5 minutes "
    "to lift the smoke, then serve the innocent."
)


def main():
    assert 1 <= len(TEXT) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
