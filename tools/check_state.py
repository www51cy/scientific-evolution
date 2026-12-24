#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
EVENT_ID_RE = re.compile(r"^E\d{6}$")
VERDICTS = {"SUPPORTED", "REFUTED", "INCONCLUSIVE", "BLOCKED"}
NEGATIVE_VERDICTS = {"REFUTED", "INCONCLUSIVE"}
LICENSE_TYPES = {
    "OPEN_BRANCH",
    "RETURN",
    "PROMOTE",
    "WRITE_CAPABILITY",
    "RELAX_CONSTRAINT",
}
EVIDENCE_REQUIRED_LICENSES = {"PROMOTE", "WRITE_CAPABILITY", "RELAX_CONSTRAINT"}
TRANSITION_TYPES = {
    "INITIALIZE_MAINLINE",
    "CONTINUE",
    "OPEN_BRANCH",
    "RETURN",
    "PROMOTE",
    "BLOCK",
}
BANNED_KEYS = {
    "attentionweights",
    "relationweights",
    "importanceweights",
    "semanticmapping",
    "semanticmap",
    "targetrelationtable",
    "targetrelations",
    "relationtable",
    "preloadedrelations",
    "relationprior",
    "attentionprior",
}


def _nonempty(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, dict)):
        return bool(value)
    return value is not None


def _nonempty_strings(value: Any) -> bool:
    return isinstance(value, list) and all(isinstance(item, str) and item.strip() for item in value)


def _normalize_key(key: str) -> str:
    return re.sub(r"[^a-z0-9]", "", key.lower())


def find_banned_keys(value: Any, path: str = "$") -> list[str]:
    found: list[str] = []
    if isinstance(value, dict):
        for key, child in value.items():
            if _normalize_key(key) in BANNED_KEYS:
                found.append(f"{path}.{key}")
            found.extend(find_banned_keys(child, f"{path}.{key}"))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            found.extend(find_banned_keys(child, f"{path}[{index}]"))
    return found


def _valid_timestamp(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None


def _find(items: list[dict[str, Any]], item_id: Any, key: str = "id") -> dict[str, Any] | None:
    for item in items:
        if item.get(key) == item_id:
            return item
    return None


def blank_state() -> dict[str, Any]:
    return {
        "schema_version": 1,
        "root": {"status": "UNRESOLVED", "question": None, "boundary": None},
        "mainline": None,
        "active_step": None,
        "steps": [],
        "gaps": [],
        "constraints": [],
        "capabilities": [],
        "branches": [],
        "licenses": [],
        "negative_results": [],
        "archived_mainlines": [],
        "last_event_id": None,
    }


def _branch_has_adjudicated_step(state: dict[str, Any], branch_id: str) -> bool:
    return any(
        step.get("parent") == branch_id and step.get("status") == "ADJUDICATED"
        for step in state["steps"]
    )


def _branch_has_supported_step(state: dict[str, Any], branch_id: str) -> bool:
    return any(
        step.get("parent") == branch_id
        and step.get("status") == "ADJUDICATED"
        and step.get("verdict") == "SUPPORTED"
        for step in state["steps"]
    )


def _validate_constraint_updates(
    items: Any,
    state: dict[str, Any],
    errors: list[str],
    context: str,
) -> list[dict[str, Any]] | None:
    if not isinstance(items, list):
        errors.append(f"{context}: constraint_delta must be a list")
        return None
    normalized: list[dict[str, Any]] = []
    local_ids: set[str] = set()
    for index, item in enumerate(items):
        prefix = f"{context}[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix}: must be an object")
            continue
        for field in ("constraint_id", "predicate", "scope"):
            if not _nonempty(item.get(field)):
                errors.append(f"{prefix}.{field}: required non-empty value")
        constraint_id = item.get("constraint_id")
        if isinstance(constraint_id, str):
            if constraint_id in local_ids:
                errors.append(f"{prefix}.constraint_id: duplicate within event")
            local_ids.add(constraint_id)
        before = item.get("feasible_before")
        after = item.get("feasible_after")
        if not _nonempty_strings(before) or not isinstance(after, list):
            errors.append(f"{prefix}: feasible_before/feasible_after must be string lists")
            continue
        if not all(isinstance(value, str) and value.strip() for value in after):
            errors.append(f"{prefix}.feasible_after: must contain non-empty strings")
            continue
        if not set(after).issubset(set(before)):
            errors.append(f"{prefix}: constraint expands feasible paths without license")
        existing = _find(state["constraints"], constraint_id, "id") if isinstance(constraint_id, str) else None
        if existing and existing.get("feasible") != before:
            errors.append(f"{prefix}.feasible_before: must equal current feasible set")
        normalized.append(
            {
                "constraint_id": constraint_id,
                "predicate": item.get("predicate"),
                "scope": item.get("scope"),
                "feasible_before": list(before),
                "feasible_after": list(after),
            }
        )
    return normalized


def replay_events(events: list[dict[str, Any]]) -> tuple[dict[str, Any], list[str]]:
    state = blank_state()
    errors: list[str] = []
    seen_event_ids: set[str] = set()
    seen_transition_ids: set[str] = set()
    root_defined = False

    for index, event in enumerate(events):
        prefix = f"event[{index}]"
        if not isinstance(event, dict):
            errors.append(f"{prefix}: must be an object")
            continue
        for banned in find_banned_keys(event, prefix):
            errors.append(f"{banned}: forbidden preinstalled structure")

        required = {"id", "type", "at", "parents", "payload"}
        missing = required - set(event)
        if missing:
            errors.append(f"{prefix}: missing fields {sorted(missing)}")
            continue
        event_id = event.get("id")
        if not isinstance(event_id, str) or not EVENT_ID_RE.match(event_id):
            errors.append(f"{prefix}.id: must match ^E[0-9]{{6}}$")
            continue
        if event_id in seen_event_ids:
            errors.append(f"{prefix}.id: duplicate event id {event_id}")
            continue
        parents = event.get("parents")
        if not isinstance(parents, list) or any(parent not in seen_event_ids for parent in parents):
            errors.append(f"{prefix}.parents: must reference prior events only")
            continue
        if not _valid_timestamp(event.get("at")):
            errors.append(f"{prefix}.at: must be ISO-8601 with timezone")
            continue
        payload = event.get("payload")
        if not isinstance(payload, dict):
            errors.append(f"{prefix}.payload: must be an object")
            continue
        seen_event_ids.add(event_id)

        event_type = event.get("type")
        before_errors = len(errors)
        context = f"{prefix}({event_type})"

        if event_type == "GENESIS":
            if index != 0:
                errors.append(f"{context}: GENESIS must be the first event")
            if payload.get("initial_root_status") != "UNRESOLVED":
                errors.append(f"{context}.initial_root_status: must be UNRESOLVED")
            if len(errors) == before_errors:
                state["gaps"].append(
                    {
                        "id": "ROOT_QUESTION_UNRESOLVED",
                        "statement": "Root question and boundary are not yet defined.",
                        "scope": "ROOT",
                        "status": "OPEN",
                        "opened_by": event_id,
                    }
                )

        elif event_type == "ROOT_DEFINED":
            if root_defined or state["root"]["status"] != "UNRESOLVED":
                errors.append(f"{context}: ROOT_DEFINED may only occur once")
            for field in ("question", "boundary"):
                if not _nonempty(payload.get(field)):
                    errors.append(f"{context}.{field}: required non-empty value")
            if len(errors) == before_errors:
                root_defined = True
                state["root"] = {
                    "status": "DEFINED",
                    "question": payload["question"],
                    "boundary": payload["boundary"],
                }
                root_gap = _find(state["gaps"], "ROOT_QUESTION_UNRESOLVED", "id")
                if root_gap:
                    root_gap["status"] = "CLOSED"
                    root_gap["closed_by"] = event_id

        elif event_type == "GAP_OPENED":
            if state["root"]["status"] != "DEFINED":
                errors.append(f"{context}: ROOT must be defined before opening gaps")
            gap_id = payload.get("gap_id")
            if not _nonempty(gap_id):
                errors.append(f"{context}.gap_id: required")
            elif _find(state["gaps"], gap_id, "id"):
                errors.append(f"{context}.gap_id: duplicate {gap_id}")
            for field in ("statement", "scope"):
                if not _nonempty(payload.get(field)):
                    errors.append(f"{context}.{field}: required")
            if len(errors) == before_errors:
                state["gaps"].append(
                    {
                        "id": gap_id,
                        "statement": payload["statement"],
                        "scope": payload["scope"],
                        "status": "OPEN",
                        "opened_by": event_id,
                    }
                )

        elif event_type == "STEP_PROPOSED":
            if state["root"]["status"] != "DEFINED":
                errors.append(f"{context}: ROOT must be defined before proposing a step")
            if state["active_step"] is not None:
                errors.append(f"{context}: an active step already exists")
            step_id = payload.get("step_id")
            if not _nonempty(step_id):
                errors.append(f"{context}.step_id: required")
            elif _find(state["steps"], step_id, "id"):
                errors.append(f"{context}.step_id: duplicate {step_id}")
            for field in (
                "parent",
                "pressure",
                "question",
                "intervention",
                "counterfactual",
                "predicted_outcomes",
                "decision_rule",
                "budget",
            ):
                if not _nonempty(payload.get(field)):
                    errors.append(f"{context}.{field}: required non-empty value")
            if payload.get("prohibitions_checked") is not True:
                errors.append(f"{context}.prohibitions_checked: must be true")
            parent = payload.get("parent")
            if state["mainline"] is None:
                if parent != "ROOT":
                    errors.append(f"{context}.parent: must be ROOT before a mainline exists")
            else:
                if parent == "ROOT":
                    errors.append(f"{context}.parent: cannot parent to ROOT while a mainline exists")
                elif parent != state["mainline"]["id"]:
                    branch = _find(state["branches"], parent, "id")
                    if not branch or branch.get("status") != "OPEN":
                        errors.append(f"{context}.parent: must reference current mainline or an open branch")
            if len(errors) == before_errors:
                step = {
                    "id": step_id,
                    "parent": parent,
                    "pressure": payload["pressure"],
                    "question": payload["question"],
                    "intervention": payload["intervention"],
                    "counterfactual": payload["counterfactual"],
                    "predicted_outcomes": payload["predicted_outcomes"],
                    "decision_rule": payload["decision_rule"],
                    "budget": payload["budget"],
                    "status": "PROPOSED",
                    "verdict": None,
                    "evidence_refs": [],
                    "consumed_by": [],
                    "capability_candidates": [],
                    "constraint_delta": [],
                    "negative_id": None,
                    "proposed_by": event_id,
                }
                state["steps"].append(step)
                state["active_step"] = step_id
                branch = _find(state["branches"], parent, "id")
                if branch:
                    branch["steps"].append(step_id)

        elif event_type == "STEP_ADJUDICATED":
            step_id = payload.get("step_id")
            step = _find(state["steps"], step_id, "id")
            if state["active_step"] != step_id:
                errors.append(f"{context}.step_id: must equal active_step")
            if not step or step.get("status") != "PROPOSED":
                errors.append(f"{context}.step_id: must reference a PROPOSED step")
            verdict = payload.get("verdict")
            if verdict not in VERDICTS:
                errors.append(f"{context}.verdict: invalid value {verdict}")
            evidence_refs = payload.get("evidence_refs")
            if not _nonempty_strings(evidence_refs) or not evidence_refs:
                errors.append(f"{context}.evidence_refs: must be a non-empty string list")
            consumed_by = payload.get("consumed_by")
            if not _nonempty_strings(consumed_by):
                errors.append(f"{context}.consumed_by: must be a string list")
            capability_candidates = payload.get("capability_candidates")
            if not _nonempty_strings(capability_candidates):
                errors.append(f"{context}.capability_candidates: must be a string list")
            normalized_constraints = _validate_constraint_updates(
                payload.get("constraint_delta"), state, errors, f"{context}.constraint_delta"
            )
            negative = payload.get("negative")
            normalized_negative = None
            if verdict in NEGATIVE_VERDICTS:
                if not isinstance(negative, dict):
                    errors.append(f"{context}.negative: required for negative verdict")
                else:
                    negative_id = negative.get("negative_id")
                    if not _nonempty(negative_id):
                        errors.append(f"{context}.negative.negative_id: required")
                    elif _find(state["negative_results"], negative_id, "id"):
                        errors.append(f"{context}.negative.negative_id: duplicate {negative_id}")
                    for field in ("scope", "conditions", "result"):
                        if not _nonempty(negative.get(field)):
                            errors.append(f"{context}.negative.{field}: required")
                    if len(errors) == before_errors:
                        normalized_negative = {
                            "id": negative_id,
                            "step_id": step_id,
                            "scope": negative["scope"],
                            "conditions": negative["conditions"],
                            "result": negative["result"],
                            "recorded_by": event_id,
                        }
            elif negative is not None:
                errors.append(f"{context}.negative: must be null for {verdict}")
            if len(errors) == before_errors:
                for delta in normalized_constraints or []:
                    existing = _find(state["constraints"], delta["constraint_id"], "id")
                    if existing:
                        existing["predicate"] = delta["predicate"]
                        existing["scope"] = delta["scope"]
                        existing["feasible"] = delta["feasible_after"]
                        existing["updated_by"] = event_id
                    else:
                        state["constraints"].append(
                            {
                                "id": delta["constraint_id"],
                                "predicate": delta["predicate"],
                                "scope": delta["scope"],
                                "feasible": delta["feasible_after"],
                                "created_by": event_id,
                            }
                        )
                if normalized_negative:
                    state["negative_results"].append(normalized_negative)
                step["status"] = "ADJUDICATED"
                step["verdict"] = verdict
                step["evidence_refs"] = evidence_refs
                step["consumed_by"] = consumed_by
                step["capability_candidates"] = capability_candidates
                step["constraint_delta"] = normalized_constraints or []
                step["negative_id"] = normalized_negative["id"] if normalized_negative else None
                step["adjudicated_by"] = event_id
                state["active_step"] = None
                branch = _find(state["branches"], step.get("parent"), "id")
                if branch:
                    branch["last_verdict"] = verdict

        elif event_type == "LICENSE_GRANTED":
            if state["root"]["status"] != "DEFINED":
                errors.append(f"{context}: ROOT must be defined before granting licenses")
            license_id = payload.get("license_id")
            if not _nonempty(license_id):
                errors.append(f"{context}.license_id: required")
            elif _find(state["licenses"], license_id, "id"):
                errors.append(f"{context}.license_id: duplicate {license_id}")
            license_type = payload.get("license_type")
            if license_type not in LICENSE_TYPES:
                errors.append(f"{context}.license_type: invalid value")
            for field in ("target", "criteria"):
                if not _nonempty(payload.get(field)):
                    errors.append(f"{context}.{field}: required")
            evidence_refs = payload.get("evidence_refs")
            if not _nonempty_strings(evidence_refs):
                errors.append(f"{context}.evidence_refs: must be a string list")
            elif license_type in EVIDENCE_REQUIRED_LICENSES and not evidence_refs:
                errors.append(f"{context}.evidence_refs: must be non-empty for {license_type}")
            if len(errors) == before_errors:
                state["licenses"].append(
                    {
                        "id": license_id,
                        "license_type": license_type,
                        "target": payload["target"],
                        "criteria": payload["criteria"],
                        "evidence_refs": evidence_refs,
                        "issued_by": event_id,
                    }
                )

        elif event_type == "CONSTRAINT_RELAXED":
            license_id = payload.get("license_id")
            license_item = _find(state["licenses"], license_id, "id")
            constraint_id = payload.get("constraint_id")
            if not license_item:
                errors.append(f"{context}.license_id: unknown prior license")
            elif license_item.get("license_type") != "RELAX_CONSTRAINT":
                errors.append(f"{context}.license_id: must reference RELAX_CONSTRAINT license")
            elif license_item.get("target") != constraint_id:
                errors.append(f"{context}.license_id: license target mismatch")
            constraint = _find(state["constraints"], constraint_id, "id")
            if not constraint:
                errors.append(f"{context}.constraint_id: unknown constraint")
            before = payload.get("feasible_before")
            after = payload.get("feasible_after")
            if not _nonempty_strings(before) or not _nonempty_strings(after):
                errors.append(f"{context}: feasible_before/feasible_after must be string lists")
            elif constraint and constraint.get("feasible") != before:
                errors.append(f"{context}.feasible_before: must equal current feasible set")
            if len(errors) == before_errors:
                constraint["feasible"] = list(after)
                constraint["relaxed_by"] = event_id

        elif event_type == "TRANSITION_APPLIED":
            if state["root"]["status"] != "DEFINED":
                errors.append(f"{context}: ROOT must be defined before transitions")
            transition_id = payload.get("transition_id")
            if not _nonempty(transition_id):
                errors.append(f"{context}.transition_id: required")
            elif transition_id in seen_transition_ids:
                errors.append(f"{context}.transition_id: duplicate {transition_id}")
            transition_type = payload.get("transition_type")
            if transition_type not in TRANSITION_TYPES:
                errors.append(f"{context}.transition_type: invalid value")
            for field in ("from", "to", "reason"):
                if not _nonempty(payload.get(field)):
                    errors.append(f"{context}.{field}: required")
            from_id = payload.get("from")
            to_id = payload.get("to")
            mainline = state["mainline"]
            branch = _find(state["branches"], from_id, "id")
            used_mainline_ids = {item.get("id") for item in state["archived_mainlines"]}
            if mainline:
                used_mainline_ids.add(mainline.get("id"))
            branch_ids = {item.get("id") for item in state["branches"]}

            if transition_type == "INITIALIZE_MAINLINE":
                if mainline is not None:
                    errors.append(f"{context}: mainline already exists")
                if from_id != "ROOT":
                    errors.append(f"{context}.from: INITIALIZE_MAINLINE requires from=ROOT")
                if to_id in branch_ids or to_id in used_mainline_ids:
                    errors.append(f"{context}.to: mainline id already in use")
            elif transition_type == "CONTINUE":
                if mainline is None or from_id != mainline.get("id") or to_id != mainline.get("id"):
                    errors.append(f"{context}: CONTINUE requires current mainline as from/to")
            elif transition_type == "OPEN_BRANCH":
                expected_parent = mainline.get("id") if mainline else "ROOT"
                if from_id != expected_parent:
                    errors.append(f"{context}.from: must equal current mainline or ROOT")
                if to_id in branch_ids or to_id in used_mainline_ids or to_id == "ROOT":
                    errors.append(f"{context}.to: branch id already in use")
            elif transition_type == "RETURN":
                expected_to = mainline.get("id") if mainline else "ROOT"
                if not branch or branch.get("status") != "OPEN":
                    errors.append(f"{context}.from: must reference an OPEN branch")
                if to_id != expected_to:
                    errors.append(f"{context}.to: must equal current mainline or ROOT")
                if branch and not _branch_has_adjudicated_step(state, from_id):
                    errors.append(f"{context}: branch must have an adjudicated step before RETURN")
                has_delta = _nonempty(payload.get("return_delta"))
                no_delta = payload.get("no_delta") is True
                if not has_delta and not no_delta:
                    errors.append(f"{context}: RETURN requires return_delta or no_delta=true")
            elif transition_type == "PROMOTE":
                if not branch or branch.get("status") not in {"OPEN", "RETURNED"}:
                    errors.append(f"{context}.from: must reference an OPEN or RETURNED branch")
                if not branch or not _branch_has_supported_step(state, from_id):
                    errors.append(f"{context}: branch requires a SUPPORTED adjudicated step")
                if to_id in branch_ids or to_id in used_mainline_ids or to_id == "ROOT":
                    errors.append(f"{context}.to: mainline id already in use")
                license_id = payload.get("license_id")
                license_item = _find(state["licenses"], license_id, "id")
                expected_target = f"{from_id}->{to_id}"
                if not license_item:
                    errors.append(f"{context}.license_id: PROMOTE requires prior license")
                elif license_item.get("license_type") != "PROMOTE":
                    errors.append(f"{context}.license_id: license type must be PROMOTE")
                elif license_item.get("target") != expected_target:
                    errors.append(f"{context}.license_id: license target must equal {expected_target}")
                elif not license_item.get("evidence_refs"):
                    errors.append(f"{context}.license_id: PROMOTE license requires evidence")

            if len(errors) == before_errors:
                seen_transition_ids.add(transition_id)
                if transition_type == "INITIALIZE_MAINLINE":
                    state["mainline"] = {"id": to_id, "parent": "ROOT", "status": "ACTIVE"}
                elif transition_type == "OPEN_BRANCH":
                    state["branches"].append(
                        {
                            "id": to_id,
                            "parent": from_id,
                            "status": "OPEN",
                            "steps": [],
                            "last_verdict": None,
                            "opened_by": event_id,
                        }
                    )
                elif transition_type == "RETURN":
                    branch["status"] = "RETURNED"
                    branch["returned_to"] = to_id
                    branch["return_delta"] = payload.get("return_delta") if not payload.get("no_delta") else "NO_DELTA"
                    branch["returned_by"] = event_id
                elif transition_type == "PROMOTE":
                    if mainline is not None:
                        archived = dict(mainline)
                        archived["status"] = "ARCHIVED"
                        state["archived_mainlines"].append(archived)
                    branch["status"] = "PROMOTED"
                    branch["promoted_to"] = to_id
                    branch["promoted_by"] = event_id
                    state["mainline"] = {"id": to_id, "parent": from_id, "status": "ACTIVE"}

        elif event_type == "CAPABILITY_WRITTEN":
            if state["root"]["status"] != "DEFINED":
                errors.append(f"{context}: ROOT must be defined before writing capabilities")
            capability_id = payload.get("capability_id")
            if not _nonempty(capability_id):
                errors.append(f"{context}.capability_id: required")
            elif _find(state["capabilities"], capability_id, "id"):
                errors.append(f"{context}.capability_id: duplicate {capability_id}")
            source_step = payload.get("source_step")
            step = _find(state["steps"], source_step, "id")
            if not step or step.get("status") != "ADJUDICATED" or step.get("verdict") != "SUPPORTED":
                errors.append(f"{context}.source_step: must reference a SUPPORTED adjudication")
            for field in ("implementation_ref", "evidence_ref", "scope"):
                if not _nonempty(payload.get(field)):
                    errors.append(f"{context}.{field}: required")
            license_id = payload.get("license_id")
            license_item = _find(state["licenses"], license_id, "id")
            if not license_item:
                errors.append(f"{context}.license_id: CAPABILITY_WRITTEN requires prior license")
            elif license_item.get("license_type") != "WRITE_CAPABILITY":
                errors.append(f"{context}.license_id: license type must be WRITE_CAPABILITY")
            elif license_item.get("target") != capability_id:
                errors.append(f"{context}.license_id: WRITE_CAPABILITY target mismatch")
            elif not license_item.get("evidence_refs"):
                errors.append(f"{context}.license_id: WRITE_CAPABILITY license requires evidence")
            if len(errors) == before_errors:
                state["capabilities"].append(
                    {
                        "id": capability_id,
                        "source_step": source_step,
                        "implementation_ref": payload["implementation_ref"],
                        "evidence_ref": payload["evidence_ref"],
                        "scope": payload["scope"],
                        "license_id": license_id,
                        "written_by": event_id,
                    }
                )

        else:
            errors.append(f"{context}: unknown event type {event_type}")

        if len(errors) == before_errors:
            state["last_event_id"] = event_id

    if not events or events[0].get("type") != "GENESIS":
        errors.append("ledger must begin with GENESIS")
    return state, errors


def validate_events(events: list[dict[str, Any]]) -> list[str]:
    _, errors = replay_events(events)
    return errors


def _diff_values(actual: Any, expected: Any, path: str = "state") -> list[str]:
    if actual == expected:
        return []
    if type(actual) is not type(expected):
        return [f"{path}: type mismatch"]
    if isinstance(actual, dict):
        diffs: list[str] = []
        for key in sorted(set(actual) | set(expected)):
            if key not in actual:
                diffs.append(f"{path}.{key}: missing")
            elif key not in expected:
                diffs.append(f"{path}.{key}: unexpected")
            else:
                diffs.extend(_diff_values(actual[key], expected[key], f"{path}.{key}"))
            if len(diffs) >= 12:
                break
        return diffs
    if isinstance(actual, list):
        if len(actual) != len(expected):
            return [f"{path}: length mismatch ({len(actual)} != {len(expected)})"]
        diffs = []
        for index, (left, right) in enumerate(zip(actual, expected)):
            diffs.extend(_diff_values(left, right, f"{path}[{index}]"))
            if len(diffs) >= 12:
                break
        return diffs
    return [f"{path}: value mismatch"] if actual != expected else []


def validate_state(state: dict[str, Any], events: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    for banned in find_banned_keys(state, "state"):
        errors.append(f"{banned}: forbidden preinstalled structure")
    if not isinstance(state, dict):
        return errors + ["state/current.json must contain an object"]
    expected, event_errors = replay_events(events)
    errors.extend(event_errors)
    if not event_errors:
        errors.extend(_diff_values(state, expected))
    return errors


def load_events(path: Path) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    for line_number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        try:
            event = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ValueError(f"line {line_number}: invalid JSON: {exc}") from exc
        if not isinstance(event, dict):
            raise ValueError(f"line {line_number}: event must be an object")
        events.append(event)
    return events


def check_repository(root: Path = ROOT) -> list[str]:
    state_path = root / "state" / "current.json"
    ledger_path = root / "ledger" / "events.jsonl"
    if not state_path.is_file():
        return ["missing state/current.json"]
    if not ledger_path.is_file():
        return ["missing ledger/events.jsonl"]
    try:
        state = json.loads(state_path.read_text(encoding="utf-8"))
        events = load_events(ledger_path)
    except (ValueError, json.JSONDecodeError) as exc:
        return [str(exc)]
    return validate_state(state, events)


def main() -> int:
    errors = check_repository()
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    events = load_events(ROOT / "ledger" / "events.jsonl")
    print(f"OK: state valid; events={len(events)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
