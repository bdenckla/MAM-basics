"""Cheap default-suite schema lint; corpus execution is change-triggered.

Oracle: mechanical comparison with the maintained Python schema. No runtime required.
Timing, catches and limitations are maintained in doc/sds-language-ports.md.
SPDX-License-Identifier: GPL-3.0-only
"""

from phonetic_mam.sds_port_check import expected_inventory, stored_inventories, equal


def test_port_tables_match_authoritative_source_schema():
    expected = {k: v for k, v in expected_inventory().items() if k != "characters"}
    for name, actual in stored_inventories():
        equal(actual, expected, name)
