#!/usr/bin/env python3
"""The honest excuse — make.fun micro bounty u-jackxyz72-the-honest-excuse-edcdb268."""

EXCUSE = (
    "Sorry — I underestimated the work, then overestimated my ability "
    "to fix it at 2 a.m.; it's late because I started late, and I'll "
    "have it to you by noon."
)


def excuse() -> str:
    """Return the winning excuse, guarding its exact 152-character form."""
    assert isinstance(EXCUSE, str), "excuse must be text"
    assert len(EXCUSE) == 152, f"excuse drifted: {len(EXCUSE)} chars"
    assert EXCUSE == EXCUSE.strip(), "excuse must not have outer whitespace"
    assert "\n" not in EXCUSE and "  " not in EXCUSE, "excuse must be one clean line"
    assert EXCUSE.endswith("."), "excuse must end with a full stop"
    return EXCUSE


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
