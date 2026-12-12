from pathlib import Path

ENTRY = "Your session has expired. Yes, the one with the unsaved form, the 2FA code from your other phone, and 14 minutes of your life. Please log in again and pretend this is security."

def write_entry() -> None:
    """Write the one-line entry to every output location available."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
        except OSError:
            continue

if __name__ == "__main__":
    write_entry()
