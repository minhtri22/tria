"""Static ledger arithmetic only.

No OS counter, job launch, watchdog or verified supervisor is implemented.
All CPU values are integer microseconds, conservatively rounded for bounds.
Unknown observations are None, never zero. This source has not been run.
"""

from dataclasses import dataclass
from typing import Optional, Sequence


@dataclass(frozen=True)
class CostRow:
    cost_id: str
    cpu_us: Optional[int]
    evidence_id: str
    # Each row must be exclusive: no inclusive parent/child duplication.


def reconcile_exclusive_cpu(
    inclusive_tree_us: Optional[int],
    rows: Sequence[CostRow],
    tolerance_us: Optional[int],
) -> str:
    """Arithmetic reconciliation; tolerance must come from qualified counters."""
    if (
        type(inclusive_tree_us) is not int
        or inclusive_tree_us < 0
        or type(tolerance_us) is not int
        or tolerance_us < 0
        or not rows
    ):
        return "HOLD"
    ids = set()
    total = 0
    for row in rows:
        if (
            not row.cost_id
            or row.cost_id in ids
            or not row.evidence_id
            or type(row.cpu_us) is not int
            or row.cpu_us < 0
        ):
            return "HOLD"
        ids.add(row.cost_id)
        total += row.cpu_us
    if abs(total - inclusive_tree_us) > tolerance_us:
        return "HOLD"
    return "ARITHMETIC_MATCH"


def budget_projection(
    cap_us: int,
    actual_us: Optional[int],
    inflight_upper_us: Optional[int],
    cleanup_reserved_us: Optional[int],
    remaining_upper_us: Optional[int],
) -> str:
    """No dispatch authority. Inputs require independent provenance."""
    values = (
        cap_us,
        actual_us,
        inflight_upper_us,
        cleanup_reserved_us,
        remaining_upper_us,
    )
    # A1-R02.a: known actual overrun takes precedence over unknown forecasts.
    if type(cap_us) is not int or cap_us < 0 or type(actual_us) is not int or actual_us < 0:
        return "HOLD"
    if actual_us > cap_us:
        return "FAIL_ACTUAL_OVERRUN"
    if any(type(value) is not int or value < 0 for value in values):
        return "HOLD"
    if (
        actual_us
        + inflight_upper_us
        + cleanup_reserved_us
        + remaining_upper_us
        > cap_us
    ):
        return "HOLD"
    return "WITHIN_ARITHMETIC_BOUND"


def fixed_event_block_cpu_us(
    measured_event_us: Sequence[int],
    valid_event_flags: Sequence[bool],
    warmup_valid: Sequence[bool],
) -> Optional[tuple[int, int]]:
    """Exact rational block coefficient: (total CPU-us, five units).

    Each event has one completed unit. No replacement or selection.
    Warm-up CPU remains separately charged in the actual ledger.
    """
    if (
        len(measured_event_us) != 5
        or len(valid_event_flags) != 5
        or len(warmup_valid) != 2
        or not all(flag is True for flag in valid_event_flags)
        or not all(flag is True for flag in warmup_valid)
        or any(type(value) is not int or value < 0 for value in measured_event_us)
    ):
        return None
    total = sum(measured_event_us)
    if total <= 0:
        return None
    return (total, 5)


def shared_startup_counter_projection(a2_actual_us, a3_remaining_upper_us,
                                      cleanup_unallocated_upper_us):
    """RP01: shared 900 CPU-s, never a fresh A3 allowance.
    Caller must reconcile disjoint cost IDs and qualified bounds separately.
    """
    return budget_projection(900_000_000, a2_actual_us, 0,
                             cleanup_unallocated_upper_us, a3_remaining_upper_us)
