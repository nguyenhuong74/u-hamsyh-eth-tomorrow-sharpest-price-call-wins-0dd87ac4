"""Write the sharpest ETH call for the next trading day to /output/entry.txt.

Deterministic, stdlib only: no network, no randomness, no clock.
The call is a fixed string, grounded in the real market on 2026-12-09:
ETH ~$1,404 (CoinGecko), down 2.3% in 24h, rejected at $1,500 after a
bounce from the $1,243 weekend low, with US spot ETH ETFs on a
multi-session net-outflow streak (reports differ on 15 vs 16 sessions,
so the call states no exact streak count) ahead of the Fed's
December 9 rate decision.
"""

import os

CALL = (
    "Short ETH tomorrow: the Fed's December 9 rate decision extends the "
    "spot ETF outflow streak and ETH breaks $1,400 support. "
    "Wrong if ETH trades above $1,490."
)


def main() -> None:
    assert 1 <= len(CALL) <= 240, "call must be 1-240 characters"
    assert CALL.startswith("Short ETH"), "call must commit to a direction"
    assert "$1,490" in CALL, "call must name an exact invalidation price"
    assert "Fed" in CALL, "call must name its catalyst"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
