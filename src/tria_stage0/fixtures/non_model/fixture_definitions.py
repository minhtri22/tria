"""A2 non-model fixture proposal: declarations, not executable fixtures.

No commands, model imports, process creation, generated data or dispatch.
The exact inputs, independently enforceable limits and expected terminal
evidence must be locked and separately admitted before A2.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class FixtureDefinition:
    fixture_id: str
    purpose: str
    required_evidence: tuple[str, ...]
    cpu_upper_us_including_cleanup: int = 120_000_000


def proposed_fixture_roster() -> tuple[FixtureDefinition, ...]:
    # Six is a maximum, not a mandatory launch count or an authorization.
    return (
        FixtureDefinition(
            "A2-F01",
            "No-op/startup and monotonic clock/counter custody",
            ("process_identity", "cpu_user_kernel", "wall_monotonic", "cleanup"),
        ),
        FixtureDefinition(
            "A2-F02",
            "Bounded synthetic CPU work with independent reference",
            ("independent_reference", "counter_resolution", "cpu_reconciliation"),
        ),
        FixtureDefinition(
            "A2-F03",
            "Bounded parent/child/grandchild lifecycle including exited children",
            ("descendant_identity", "exited_child_cpu", "tree_reconciliation"),
        ),
        FixtureDefinition(
            "A2-F04",
            "Known allocation and synchronized tree memory evidence",
            ("allocation_contract", "rss_sampling", "commit_guard", "peak_evidence"),
        ),
        FixtureDefinition(
            "A2-F05",
            "Known byte counts, temporary high-water and durable output",
            ("input_output_bytes", "temp_high_water", "artifact_hash", "disk_guard"),
        ),
        FixtureDefinition(
            "A2-F06",
            "Deliberate bounded stop/failure and complete terminal cleanup",
            ("independent_stop_bound", "terminal_reason", "tree_drained", "cleanup_cpu"),
        ),
    )


@dataclass(frozen=True)
class FixtureInputContract:
    fixture_id: str
    input_parameters: tuple
    expected_relationships: tuple[str, ...]
    mandatory_terminal_evidence: tuple[str, ...]


def concrete_input_contracts():
    """Finite static input contracts, not independent containment proof.
    No process/file operations or model imports. Execution adapter is deferred.
    All magnitudes are proposed and fixed here for independent review.
    """
    terminal = ("root/descendant IDs and terminal states",
                "inclusive user+kernel CPU and wall interval",
                "exclusive cost IDs incl failed work and cleanup",
                "no live descendants; cleanup result and actual CPU")
    return (
        FixtureInputContract("A2-F01", (("payload_iterations", 0), ("starts", 1)),
            ("monotonic end >= start", "CPU delta >= 0", "normal exit"), terminal),
        FixtureInputContract("A2-F02", (("iterations", 4096), ("modulus", 65521)),
            ("deterministic checksum equals 4096*4095/2 modulo 65521 = 65393",
             "qualified reference and measured CPU agree within frozen tolerance"), terminal),
        FixtureInputContract("A2-F03", (("parents", 1), ("children", 1), ("grandchildren", 1),
                                          ("iterations_per_process", 4096)),
            ("all three identities observed", "child and grandchild exit before root",
             "tree CPU includes both exited descendants exactly once"), terminal),
        FixtureInputContract("A2-F04", (("payload_bytes", 1048576), ("touch_stride", 4096)),
            ("256 touched offsets", "allocation payload is not RSS",
             "synchronized peak and independent memory guard both recorded"), terminal),
        FixtureInputContract("A2-F05", (("payload_bytes", 4096), ("byte_value", 65),
                                          ("temp_copies", 1), ("durable_copies", 1)),
            ("each complete payload exactly 4096 bytes",
             "cumulative produced payload 8192 bytes before metadata",
             "temp and durable payload equality, cleanup evidenced"), terminal),
        FixtureInputContract("A2-F06", (("root_count", 1), ("child_count", 1),
                                          ("maximum_work_units_before_stop_request", 4096)),
            ("one deliberate bounded stop request", "no further work after terminal",
             "root and child drained; incomplete output charged"), terminal),
    )


def synthetic_checksum(iterations):
    """Pure finite reference workload only; not invoked during A1."""
    if type(iterations) is not int or iterations != 4096:
        raise ValueError("frozen input")
    total = 0
    for i in range(iterations):
        total = (total + i) % 65521
    return total


def bounded_payload(fixture_id, *, role=None):
    """Finite local payload primitives for a separately admitted adapter.
    No child creation, file access, OS supervision, or automatic dispatch.
    A1 never invokes these functions.
    """
    if fixture_id=="A2-F01" and role is None:
        return {"payload_iterations":0}
    if fixture_id=="A2-F02" and role is None:
        return {"iterations":4096,"checksum":synthetic_checksum(4096)}
    if fixture_id=="A2-F03" and role in ("root","child","grandchild"):
        return {"role":role,"iterations":4096,"checksum":synthetic_checksum(4096)}
    if fixture_id=="A2-F04" and role is None:
        data=bytearray(1048576)
        for offset in range(0,len(data),4096):
            data[offset]=1
        # Adapter holds this payload live across its separately bound sampling window.
        return data
    if fixture_id=="A2-F05" and role is None:
        return b"A"*4096
    if fixture_id=="A2-F06" and role in ("root","child"):
        return {"role":role,"maximum_work_units":4096,
                "checksum_if_completed":synthetic_checksum(4096)}
    raise ValueError("fixture input contract")


def adapter_requirements():
    """Closed source-level boundary, NOT a command or a launch authority."""
    return (
        ("A2-F01","one startup/exit; qualified reference and terminal clocks"),
        ("A2-F02","run exact finite payload; independent CPU reference"),
        ("A2-F03","existing tree adapter; root/child/grandchild identity and exited CPU"),
        ("A2-F04","hold 1 MiB touched payload live until synchronized sample; RSS guard"),
        ("A2-F05","write exact payload twice in isolated authorized root; readback and cleanup"),
        ("A2-F06","existing independently bounded stop; root+child terminal drain"),
    )
