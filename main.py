"""Write the one-line recipe entry to /output/entry.txt.

Winner of a 20-candidate pairwise elimination judged on appetite,
specificity, cookability, and fine-dining feel (see CANDIDATES.md):
cold-pan rendering gives glass-crisp chicken skin, and a two-minute
orange-marmalade and soy-sauce lacquer makes three cheap ingredients
taste expensive.
"""

from pathlib import Path

ENTRY = (
    "Start chicken thighs skin-down in a cold pan for 12 minutes until "
    "glass-crisp, then flip and lacquer them with orange marmalade and "
    "soy sauce for 2 minutes."
)


def output_path() -> Path:
    """Prefer the harness path /output; fall back to ./output locally."""
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    output_path().write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
