# Call the Bitcoin number — deterministic entry generator.
# Emits one line: a definite Bitcoin price call for 00:00 UTC Dec 8, 2026
# plus a single causal sentence. No network, no file reads, no secrets.

import os

ENTRY = "$41,850 at 00:00 UTC Dec 8: breaking the Dec 4 low of $42,000 triggers cascading long liquidations and spot ETF outflows, a 3% slide from $43,200."

def main():
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
