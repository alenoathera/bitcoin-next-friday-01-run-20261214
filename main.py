import os
from pathlib import Path

CALL_LINE = (
    "Bitcoin settles at $44,835 on Friday, Dec 18 as dealer hedging "
    "around downside put strikes into monthly options expiry pulls spot lower."
)


def resolve_output_dir() -> Path:
    """Return the configured make.fun output directory or default /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> None:
    """Write the deterministic one-line BTC call to entry.txt."""
    payload = CALL_LINE.encode("ascii")
    if not 1 <= len(CALL_LINE) <= 160 or b"\n" in payload or b"\r" in payload:
        raise ValueError("CALL_LINE violates single-line length or newline gate")
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(payload)


if __name__ == "__main__":
    main()
