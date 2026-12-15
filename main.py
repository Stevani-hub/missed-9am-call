import os

LINE = (
    "Sorry I missed the 9 AM call — my calendar said 9, my body said "
    "'absolutely not,' and my body had admin access."
)


def main() -> None:
    # Gate: exactly one excuse line, no alarm-clock or traffic clichés.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 30, len(LINE.split())
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
