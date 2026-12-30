from pathlib import Path


def count_fields(line: str) -> int:
    count = 1
    in_quotes = False
    for ch in line:
        if ch == '"':
            in_quotes = not in_quotes
        elif ch == "," and not in_quotes:
            count += 1
    return count


def main() -> None:
    input_dir = Path("/input")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    in_files = [p for p in input_dir.iterdir() if p.is_file() and p.suffix == ".in"]
    if not in_files:
        in_files = [p for p in input_dir.iterdir() if p.is_file()]
    if len(in_files) != 1:
        raise RuntimeError(f"Expected 1 file in /input, found {len(in_files)}")

    in_file = in_files[0]
    out_file = output_dir / f"{in_file.stem}.out"

    data = in_file.read_text(encoding="utf-8").replace("\r\n", "\n")
    if data.endswith("\n"):
        data = data[:-1]

    lines = data.split("\n") if data or in_file.stat().st_size > 0 else []
    results = [str(count_fields(line)) for line in lines]

    out_text = "\n".join(results) + ("\n" if results else "")
    with out_file.open("w", encoding="utf-8", newline="\n") as f:
        f.write(out_text)


if __name__ == "__main__":
    main()
