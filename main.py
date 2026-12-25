"""Write the deterministic competition entry."""

from pathlib import Path


LINE = "I resolved to keep my inbox at zero; I broke it by marking 312 unread emails as read and giving myself Employee of the Month."


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
