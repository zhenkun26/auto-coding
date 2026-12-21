"""Unit tests for the atomic state manager ``scripts/manage_state.py``."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import manage_state


def init_state(tmp_path: Path, route: str = "Standard") -> Path:
    """Create an initialized state file and return its path."""
    path = tmp_path / "ai_pipeline" / "state.json"
    assert manage_state.main(["init", str(path), "--route", route]) == 0
    return path


def read_json(path: Path) -> dict:
    """Read the state file as JSON."""
    return json.loads(path.read_text(encoding="utf-8"))


def test_should_initialize_state_with_route(tmp_path: Path) -> None:
    """Given init, the state file carries the route and zeroed fields."""
    path = init_state(tmp_path, route="High-risk")

    state = read_json(path)

    assert state["route"] == "High-risk"
    assert state["phase"] == "plan"
    assert state["self_heal_round"] == 0
    assert state["escape_hatches"] == []


def test_should_merge_updates_and_refresh_timestamp(tmp_path: Path) -> None:
    """Given update --set pairs, fields merge without dropping prior state."""
    path = init_state(tmp_path)

    exit_code = manage_state.main(
        [
            "update",
            str(path),
            "--set",
            "phase=implement",
            "--set",
            "current_task=T003",
            "--set",
            "self_heal_round=2",
        ]
    )

    assert exit_code == 0
    state = read_json(path)
    assert state["phase"] == "implement"
    assert state["current_task"] == "T003"
    assert state["self_heal_round"] == 2
    assert state["route"] == "Standard"


def test_should_coerce_list_fields_from_semicolon_strings(tmp_path: Path) -> None:
    """Given an escape_hatches update, the value becomes a JSON list."""
    path = init_state(tmp_path)

    manage_state.main(
        ["update", str(path), "--set", "escape_hatches=T001 L0: Any;T004 L1: cast()"]
    )

    assert read_json(path)["escape_hatches"] == ["T001 L0: Any", "T004 L1: cast()"]


def test_should_reject_unknown_fields(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    """Given an unknown --set key, update exits 2 without writing."""
    path = init_state(tmp_path)

    exit_code = manage_state.main(["update", str(path), "--set", "bogus=1"])

    assert exit_code == 2
    assert "unknown state field" in capsys.readouterr().err


def test_should_refuse_update_on_empty_state(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    """Given a missing state file, update exits 2 with a hint to init."""
    path = tmp_path / "state.json"

    exit_code = manage_state.main(["update", str(path), "--set", "phase=verify"])

    assert exit_code == 2
    assert "run init first" in capsys.readouterr().err


def test_should_refuse_unqualified_clear_without_changing_record(tmp_path: Path) -> None:
    """Legacy clear calls cannot erase recovery information."""
    path = init_state(tmp_path)
    original = path.read_bytes()
    assert manage_state.main(["clear", str(path)]) == 2
    assert path.read_bytes() == original


def test_should_read_back_breakpoint_summary(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    """Given a populated state, read prints the breakpoint summary line."""
    path = init_state(tmp_path)
    manage_state.main(
        ["update", str(path), "--set", "current_task=T007", "--set", "current_file=src/a.py"]
    )

    assert manage_state.main(["read", str(path)]) == 0

    out = capsys.readouterr().out
    assert "breakpoint: plan/T007 (file: src/a.py" in out


def test_should_fail_cleanly_on_corrupt_state(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    """Given a corrupt state file, read exits 1 with a corruption message."""
    path = tmp_path / "state.json"
    path.write_text("{not json", encoding="utf-8")

    with pytest.raises(SystemExit) as excinfo:
        manage_state.main(["read", str(path)])

    assert excinfo.value.code == 1
    assert "corrupt state file" in capsys.readouterr().err


def test_should_not_leave_temp_files_after_writes(tmp_path: Path) -> None:
    """Given repeated updates, no temp files remain alongside the state file."""
    path = init_state(tmp_path)
    for round_no in range(3):
        manage_state.main(
            ["update", str(path), "--set", f"self_heal_round={round_no}"]
        )

    leftovers = list(path.parent.glob("*.tmp"))

    assert leftovers == []


def test_should_coerce_list_fields_from_json_arrays(tmp_path: Path) -> None:
    """Given a JSON array literal, items may contain semicolons intact."""
    path = init_state(tmp_path)

    manage_state.main(
        [
            "update",
            str(path),
            "--set",
            'escape_hatches=["T001 L0: Any; deferred", "T004 L1: cast()"]',
        ]
    )

    assert read_json(path)["escape_hatches"] == [
        "T001 L0: Any; deferred",
        "T004 L1: cast()",
    ]


def test_should_reject_invalid_json_array(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    """Given a malformed JSON array, update exits 2 without writing."""
    path = init_state(tmp_path)

    with pytest.raises(SystemExit) as excinfo:
        manage_state.main(["update", str(path), "--set", "escape_hatches=[unclosed"])

    assert excinfo.value.code == 2
    assert "JSON array is invalid" in capsys.readouterr().err
    assert read_json(path)["escape_hatches"] == []


def test_should_reject_json_array_with_non_string_items(
    tmp_path: Path, capsys: pytest.CaptureFixture
) -> None:
    """Given a JSON array of non-strings, update exits 2 without writing."""
    path = init_state(tmp_path)

    with pytest.raises(SystemExit) as excinfo:
        manage_state.main(["update", str(path), "--set", "escape_hatches=[1, 2]"])

    assert excinfo.value.code == 2
    assert "JSON array of strings" in capsys.readouterr().err
    assert read_json(path)["escape_hatches"] == []


def ready_state(tmp_path: Path) -> Path:
    path = init_state(tmp_path)
    assert manage_state.main([
        "update", str(path), "--set", "objective=Expose the existing behavior via CLI",
        "--set", "boundary=Local source changes only; no push",
        "--set", 'completed=["CLI behavior implemented"]',
        "--set", 'evidence=["Acceptance command and output: docs/checks.txt"]',
        "--set", "resume_hint=Report local delivery",
    ]) == 0
    return path


def test_append_evidence_retains_order_conflicts_and_literal_references(tmp_path: Path) -> None:
    path = ready_state(tmp_path)
    previous = read_json(path)["evidence"]
    first = "[review];receipt.md#check=1&status=UNKNOWN"
    second = "report/β#FAIL"
    assert manage_state.main([
        "update", str(path), "--append-evidence", first, "--set", "phase=verify",
        "--append-evidence", second,
    ]) == 0
    assert manage_state.main(["update", str(path), "--append-evidence", first]) == 0
    state = read_json(path)
    assert state["evidence"] == [*previous, first, second, first]
    assert state["phase"] == "verify"
    assert state["status"] == "active"


def test_append_to_blocked_legacy_record_preserves_status_and_refreshes_time(tmp_path: Path) -> None:
    path = tmp_path / "legacy.json"
    legacy = {"route": "Standard", "phase": "verify", "status": "blocked", "last_update": "2026-01-01"}
    path.write_text(json.dumps(legacy), encoding="utf-8")
    assert manage_state.main(["update", str(path), "--append-evidence", "missing-device.md"]) == 0
    updated = read_json(path)
    timestamp = updated.pop("last_update")
    assert timestamp != legacy.pop("last_update")
    assert updated == {**legacy, "evidence": ["missing-device.md"]}


@pytest.mark.parametrize("changes", [
    ["--append-evidence", "new", "--set", "evidence=[]"],
    ["--set", "evidence=[]", "--append-evidence", "new"],
    ["--set", "evidence=first", "--set", "evidence=second"],
    ["--append-evidence", "valid", "--append-evidence", "  "],
    ["--append-evidence", "valid", "--set", "status=UNKNOWN"],
])
def test_invalid_evidence_update_preserves_entire_record(tmp_path: Path, changes: list[str]) -> None:
    path = ready_state(tmp_path)
    original = path.read_bytes()
    assert manage_state.main(["update", str(path), "--set", "phase=verify", *changes]) == 2
    assert path.read_bytes() == original


@pytest.mark.parametrize("first,second", [
    ("status=UNKNOWN", "status=active"),
    ("status=active", "status=blocked"),
    ("phase=oops", "phase=verify"),
])
def test_repeated_replacement_cannot_mask_an_invalid_or_conflicting_change(
    tmp_path: Path, first: str, second: str,
) -> None:
    path = ready_state(tmp_path)
    assert manage_state.main(["update", str(path), "--set", "status=blocked"]) == 0
    original = path.read_bytes()
    assert manage_state.main([
        "update", str(path), "--set", first, "--append-evidence", "review.md", "--set", second,
    ]) == 2
    assert path.read_bytes() == original


@pytest.mark.parametrize("corruption", ["invalid_bytes", "invalid_escape"])
def test_damaged_evidence_fails_before_opening_a_recovery_file(tmp_path: Path, corruption: str) -> None:
    path = ready_state(tmp_path)
    if corruption == "invalid_bytes":
        path.write_bytes(b"\xff")
    else:
        state = read_json(path)
        state["evidence"] = ["bad\ud800"]
        path.write_text(json.dumps(state), encoding="utf-8")
    original = path.read_bytes()
    with pytest.raises(SystemExit) as error:
        manage_state.main(["update", str(path), "--append-evidence", "review.md"])
    assert error.value.code == 1
    assert path.read_bytes() == original
    assert not list(path.parent.glob("*.tmp"))


@pytest.mark.parametrize("changes", [
    ["update", "--set", "last_update=bad\udcff", "--append-evidence", "review.md"],
    ["complete", "--summary", "bad\udcff"],
    ["clear", "--summary", "bad\udcff"],
])
def test_invalid_cli_text_cannot_be_overwritten_or_reach_the_writer(
    tmp_path: Path, changes: list[str],
) -> None:
    path = ready_state(tmp_path)
    original = path.read_bytes()
    assert manage_state.main([changes[0], str(path), *changes[1:]]) == 2
    assert path.read_bytes() == original
    assert not list(path.parent.glob("*.tmp"))


def test_explicit_evidence_replacement_still_replaces(tmp_path: Path) -> None:
    path = ready_state(tmp_path)
    assert manage_state.main(["update", str(path), "--set", 'evidence=["a;b","c"]']) == 0
    assert read_json(path)["evidence"] == ["a;b", "c"]


@pytest.mark.parametrize("field", ["evidence", "status"])
def test_duplicate_json_keys_rejected_before_unrelated_edit(tmp_path: Path, field: str) -> None:
    path = ready_state(tmp_path)
    original = path.read_text(encoding="utf-8")
    extra = '["first"]' if field == "evidence" else '"completed"'
    path.write_text(f'{{"{field}":{extra},' + original[1:], encoding="utf-8")
    before = path.read_bytes()
    with pytest.raises(SystemExit) as excinfo:
        manage_state.main(["update", str(path), "--set", "phase=verify"])
    assert excinfo.value.code == 1
    assert path.read_bytes() == before


def test_update_requires_a_change(tmp_path: Path) -> None:
    path = ready_state(tmp_path)
    original = path.read_bytes()
    assert manage_state.main(["update", str(path)]) == 2
    assert path.read_bytes() == original


@pytest.mark.parametrize("command", ["complete", "clear"])
def test_completion_preserves_record_and_rejects_overwrite(tmp_path: Path, command: str) -> None:
    path = ready_state(tmp_path)
    before = read_json(path)
    assert manage_state.main([command, str(path), "--summary", "CLI acceptance passed"]) == 0
    completed = read_json(path)
    assert completed["status"] == "completed"
    assert completed["phase"] == "handoff"
    for key in ("boundary", "completed", "evidence", "resume_hint", "started_at"):
        assert completed[key] == before[key]
    original = path.read_bytes()
    assert manage_state.main(["init", str(path), "--route", "Fast"]) == 2
    assert manage_state.main(["update", str(path), "--set", "status=active"]) == 2
    assert manage_state.main(["update", str(path), "--append-evidence", "late-review.md"]) == 2
    assert manage_state.main(["complete", str(path), "--summary", "Again"]) == 2
    assert path.read_bytes() == original


@pytest.mark.parametrize("pair", [
    'remaining=["Wire CLI"]', 'blockers=["Environment unavailable"]', "status=blocked",
    "objective=", "boundary= ", "completed=[]", "evidence=[]",
])
def test_completion_rejects_incomplete_record(tmp_path: Path, pair: str) -> None:
    path = ready_state(tmp_path)
    assert manage_state.main(["update", str(path), "--set", pair]) == 0
    original = path.read_bytes()
    assert manage_state.main(["complete", str(path), "--summary", "Done"]) == 2
    assert path.read_bytes() == original


@pytest.mark.parametrize("pair", [
    "route=unknown", "phase=done", "status=completed", "completion_summary=Done",
    "self_heal_round=-1", 'evidence=[" "]',
])
def test_invalid_multi_update_is_all_or_nothing(tmp_path: Path, pair: str) -> None:
    path = init_state(tmp_path)
    original = path.read_bytes()
    assert manage_state.main(["update", str(path), "--set", "current_task=changed", "--set", pair]) == 2
    assert path.read_bytes() == original


def test_init_preserves_active_record(tmp_path: Path) -> None:
    path = ready_state(tmp_path)
    original = path.read_bytes()
    assert manage_state.main(["init", str(path), "--route", "Fast"]) == 2
    assert path.read_bytes() == original


def test_legacy_record_remains_readable_and_can_be_enriched(tmp_path: Path) -> None:
    path = tmp_path / "legacy.json"
    path.write_text(json.dumps({"route": "Standard", "phase": "verify", "last_update": "2026-09-01"}))
    assert manage_state.main(["read", str(path)]) == 0
    assert manage_state.main(["complete", str(path), "--summary", "Done"]) == 2
    assert manage_state.main(["update", str(path), "--set", "self_heal_round=8"]) == 0
    assert read_json(path)["self_heal_round"] == 8


@pytest.mark.parametrize("field", ["remaining", "blockers"])
def test_completion_does_not_assume_missing_legacy_work_fields_are_empty(tmp_path: Path, field: str) -> None:
    path = ready_state(tmp_path)
    state = read_json(path)
    state.pop(field)
    path.write_text(json.dumps(state))
    original = path.read_bytes()
    assert manage_state.main(["complete", str(path), "--summary", "Done"]) == 2
    assert path.read_bytes() == original
    assert manage_state.main(["update", str(path), "--set", f"{field}=[]"]) == 0
    assert manage_state.main(["complete", str(path), "--summary", "Done"]) == 0


def test_failed_replace_preserves_original_and_recovery_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    path = ready_state(tmp_path)
    original = path.read_bytes()

    def fail_replace(*args: object) -> None:
        raise OSError("simulated destination failure")

    monkeypatch.setattr(manage_state.os, "replace", fail_replace)
    with pytest.raises(OSError, match="simulated destination failure"):
        manage_state.main(["update", str(path), "--set", "current_task=next"])
    assert path.read_bytes() == original
    recovery = list(path.parent.glob("*.tmp"))
    assert len(recovery) == 1
    assert read_json(recovery[0])["current_task"] == "next"


def test_symlink_destination_is_not_replaced(tmp_path: Path) -> None:
    path = ready_state(tmp_path)
    link = tmp_path / "linked.json"
    link.symlink_to(path)
    original = path.read_bytes()
    with pytest.raises(OSError, match="symlink"):
        manage_state.main(["update", str(link), "--set", "current_task=next"])
    assert link.is_symlink()
    assert path.read_bytes() == original


def test_reference_schema_tracks_runtime_fields() -> None:
    schema = read_json(Path(manage_state.__file__).with_name("state_schema.json"))
    assert set(schema["properties"]) == manage_state.SCHEMA_FIELDS
    for key, choices in manage_state.ENUM_FIELDS.items():
        assert set(schema["properties"][key]["enum"]) == choices
