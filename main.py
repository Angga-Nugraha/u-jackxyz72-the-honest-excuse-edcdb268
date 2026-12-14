#!/usr/bin/env python3
"""The honest excuse — make.fun micro bounty u-jackxyz72-the-honest-excuse-edcdb268."""

EXCUSE = (
    "Sorry — I underestimated the work, then overestimated my ability "
    "to fix it at 2 a.m.; it's late because I started late, and I'll "
    "have it to you by noon."
)


def excuse() -> str:
    """Return the winning excuse, guarding its exact 152-character form."""
    assert len(EXCUSE) == 152, f"excuse drifted: {len(EXCUSE)} chars"
    return EXCUSE


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
