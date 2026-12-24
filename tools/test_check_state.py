from __future__ import annotations

import copy
import unittest

from tools.check_state import check_repository, replay_events, validate_events, validate_state


AT = "2026-12-24T09:19:24Z"


def make_event(index: int, event_type: str, payload: dict, parents=None) -> dict:
    return {
        "id": f"E{index:06d}",
        "type": event_type,
        "at": AT,
        "parents": parents or [],
        "payload": payload,
    }


def genesis() -> list[dict]:
    return [make_event(0, "GENESIS", {"initial_root_status": "UNRESOLVED"})]


def root_defined(index: int = 1) -> dict:
    return make_event(
        index,
        "ROOT_DEFINED",
        {
            "question": "Does intervention X change outcome Y?",
            "boundary": "Synthetic test boundary only",
        },
        [f"E{index - 1:06d}"],
    )


def proposed_step(index: int, step_id: str = "S001", parent: str = "ROOT") -> dict:
    return make_event(
        index,
        "STEP_PROPOSED",
        {
            "step_id": step_id,
            "parent": parent,
            "pressure": "G001",
            "question": "Does X change Y?",
            "intervention": "Change X while holding Z fixed",
            "counterfactual": "If X has no effect, Y remains unchanged",
            "predicted_outcomes": ["Y changes when X changes"],
            "decision_rule": "SUPPORTED iff intervention changes Y in three trials",
            "budget": {"runs": 3},
            "prohibitions_checked": True,
        },
        [f"E{index - 1:06d}"],
    )


def adjudication(
    index: int,
    step_id: str = "S001",
    verdict: str = "SUPPORTED",
    negative=None,
    constraints=None,
) -> dict:
    return make_event(
        index,
        "STEP_ADJUDICATED",
        {
            "step_id": step_id,
            "verdict": verdict,
            "evidence_refs": ["ev-001"],
            "consumed_by": ["S002"],
            "capability_candidates": ["CAP001"],
            "constraint_delta": constraints or [],
            "negative": negative,
        },
        [f"E{index - 1:06d}"],
    )


def transition(
    index: int,
    transition_id: str,
    transition_type: str,
    from_id: str,
    to_id: str,
    **extra,
) -> dict:
    payload = {
        "transition_id": transition_id,
        "transition_type": transition_type,
        "from": from_id,
        "to": to_id,
        "reason": "test transition",
    }
    payload.update(extra)
    return make_event(index, "TRANSITION_APPLIED", payload, [f"E{index - 1:06d}"])


def valid_mainline_branch_events() -> list[dict]:
    return genesis() + [
        root_defined(1),
        transition(2, "T001", "INITIALIZE_MAINLINE", "ROOT", "M001"),
        transition(3, "T002", "OPEN_BRANCH", "M001", "B001"),
        proposed_step(4, "S001", "B001"),
        adjudication(5, "S001", "SUPPORTED"),
    ]


class ValidationTests(unittest.TestCase):
    def test_repository_blank_state_passes(self):
        self.assertEqual(check_repository(), [])

    def test_genesis_replay_produces_blank_root_gap(self):
        state, errors = replay_events(genesis())
        self.assertEqual(errors, [])
        self.assertEqual(state["root"]["status"], "UNRESOLVED")
        self.assertEqual(state["gaps"][0]["id"], "ROOT_QUESTION_UNRESOLVED")
        self.assertEqual(state["last_event_id"], "E000000")

    def test_step_requires_defined_root(self):
        errors = validate_events(genesis() + [proposed_step(1)])
        self.assertTrue(any("ROOT must be defined" in error for error in errors))

    def test_step_requires_counterfactual(self):
        event = proposed_step(2)
        event["payload"]["counterfactual"] = ""
        errors = validate_events(genesis() + [root_defined(1), event])
        self.assertTrue(any("counterfactual" in error for error in errors))

    def test_banned_preinstalled_key_is_rejected(self):
        state, errors = replay_events(genesis())
        self.assertEqual(errors, [])
        state["relation_weights"] = {"x": 1}
        errors = validate_state(state, genesis())
        self.assertTrue(any("forbidden preinstalled structure" in error for error in errors))

    def test_refuted_result_requires_negative_record(self):
        events = genesis() + [
            root_defined(1),
            proposed_step(2),
            adjudication(3, verdict="REFUTED", negative=None),
        ]
        errors = validate_events(events)
        self.assertTrue(any("negative" in error for error in errors))

    def test_constraint_delta_must_narrow_paths(self):
        events = genesis() + [
            root_defined(1),
            proposed_step(2),
            adjudication(
                3,
                constraints=[
                    {
                        "constraint_id": "C001",
                        "predicate": "only path A",
                        "scope": "test",
                        "feasible_before": ["A"],
                        "feasible_after": ["A", "B"],
                    }
                ],
            ),
        ]
        errors = validate_events(events)
        self.assertTrue(any("expands feasible" in error for error in errors))

    def test_branch_return_requires_adjudication_and_delta(self):
        events = genesis() + [
            root_defined(1),
            transition(2, "T001", "INITIALIZE_MAINLINE", "ROOT", "M001"),
            transition(3, "T002", "OPEN_BRANCH", "M001", "B001"),
            proposed_step(4, "S001", "B001"),
            transition(5, "T003", "RETURN", "B001", "M001"),
        ]
        errors = validate_events(events)
        self.assertTrue(any("adjudicated step" in error for error in errors))
        self.assertTrue(any("return_delta" in error for error in errors))

    def test_branch_promotion_requires_license(self):
        events = valid_mainline_branch_events() + [
            transition(6, "T003", "PROMOTE", "B001", "M002")
        ]
        errors = validate_events(events)
        self.assertTrue(any("PROMOTE requires prior license" in error for error in errors))

    def test_licensed_promotion_archives_old_mainline(self):
        events = valid_mainline_branch_events() + [
            make_event(
                6,
                "LICENSE_GRANTED",
                {
                    "license_id": "L001",
                    "license_type": "PROMOTE",
                    "target": "B001->M002",
                    "criteria": "branch passed supported adjudication",
                    "evidence_refs": ["ev-001"],
                },
            ),
            transition(7, "T003", "PROMOTE", "B001", "M002", license_id="L001"),
        ]
        state, errors = replay_events(events)
        self.assertEqual(errors, [])
        self.assertEqual(state["mainline"]["id"], "M002")
        self.assertEqual(state["archived_mainlines"][0]["id"], "M001")
        branch = state["branches"][0]
        self.assertEqual(branch["status"], "PROMOTED")
        self.assertEqual(branch["promoted_to"], "M002")

    def test_licensed_capability_write_passes(self):
        events = genesis() + [
            root_defined(1),
            proposed_step(2),
            adjudication(
                3,
                constraints=[
                    {
                        "constraint_id": "C001",
                        "predicate": "only path A",
                        "scope": "test",
                        "feasible_before": ["A", "B"],
                        "feasible_after": ["A"],
                    }
                ],
            ),
            make_event(
                4,
                "LICENSE_GRANTED",
                {
                    "license_id": "L001",
                    "license_type": "WRITE_CAPABILITY",
                    "target": "CAP001",
                    "criteria": "supported adjudication with reproducible evidence",
                    "evidence_refs": ["ev-001"],
                },
            ),
            make_event(
                5,
                "CAPABILITY_WRITTEN",
                {
                    "capability_id": "CAP001",
                    "source_step": "S001",
                    "implementation_ref": "qlib@abc#path",
                    "evidence_ref": "ev-001",
                    "scope": "reproducible baseline",
                    "license_id": "L001",
                },
            ),
        ]
        state, errors = replay_events(events)
        self.assertEqual(errors, [])
        self.assertEqual(state["capabilities"][0]["id"], "CAP001")
        self.assertEqual(state["constraints"][0]["feasible"], ["A"])
        self.assertEqual(state["steps"][0]["consumed_by"], ["S002"])

    def test_state_drift_is_detected(self):
        events = genesis()
        state, errors = replay_events(events)
        self.assertEqual(errors, [])
        drifted = copy.deepcopy(state)
        drifted["mainline"] = {"id": "M001", "parent": "ROOT", "status": "ACTIVE"}
        errors = validate_state(drifted, events)
        self.assertTrue(any("mainline" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
