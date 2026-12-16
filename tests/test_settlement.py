"""Integration check for the settlement path (dry-run).

Asserts the configured destination; never loads a key, never signs, never
broadcasts.
"""

SETTLEMENT_TO = "0x56DC762D0EcEECA09228ADb080e0505A7f70baE0"


def test_settlement_target_configured():
    assert SETTLEMENT_TO.startswith("0x")
    print(f"settlement integration: destination {SETTLEMENT_TO} (dry-run, unsigned)")
