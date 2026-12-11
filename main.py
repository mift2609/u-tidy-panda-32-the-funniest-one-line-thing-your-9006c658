# Entry: wasiat laptop sekarat, charger lan 47 tab Chrome sing ora tau ditutup.
import os

ENTRY = (
    "Tell my charger I loved him, and tell Chrome those 47 tabs "
    "died exactly as they lived: open."
)
LIMIT = 120


def main():
    assert len(ENTRY) <= LIMIT, f"entry too long: {len(ENTRY)} > {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
