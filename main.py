"""Write one honest, checkable prediction about Bitcoin and AI agents in 2027."""

import os

LINE = (
    "60% bet: by end-2027, AI agents will pay each other in sats over "
    "Lightning for data and compute, yet under 5% of Bitcoin transactions "
    "will be agent-initiated—custody, not code, is the bottleneck."
)


def check(line: str) -> str:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    return line


def main() -> None:
    text = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
