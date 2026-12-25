# MW-001 Independent Review Handoff

## Assignment
Act as the independent review window for the existing MW-001 multi-window collaboration method asset.

## Role boundary
- Do not modify the evidence, implementation, or source records being reviewed.
- Do not assume a review has passed merely because a node or report says PASS.
- Do not create additional collaboration roles or replace the repository's existing two-role model.
- Work from the repository's current committed state; record the exact HEAD SHA reviewed.

## Review scope
1. Read the current collaboration rules in HANDOFF.md, GOVERNANCE.md, AGENTS.md, and science/MULTI_WINDOW_COLLABORATION.md.
2. Determine whether the remote repository actually functions as a task relay: can a separately operating window discover an assigned task, recover sufficient context, execute the assigned review, and write its result back to the repository?
3. Distinguish documented procedure from demonstrated execution. In particular, MW-001 being RECORDED is not evidence that an actual cross-window handoff has succeeded.
4. Check whether any automated consumer or trigger exists (for example, a workflow or runner) that discovers and dispatches remote handoff tasks. Do not infer automatic dispatch from the existence of a handoff file.
5. Inspect relevant workflow and validation evidence. Do not claim tests passed unless an actual run and its evidence are available.

## Required output
Write a review result to a separate review artifact or branch/PR, without changing the source handoff or reviewed evidence. Include:
- reviewed HEAD SHA;
- files and workflows inspected;
- reproducible evidence and commands/results where available;
- findings separating implemented, documented, and actually demonstrated capabilities;
- blockers and unresolved gaps;
- a clear PASS / LIMITED PASS / FAIL ruling;
- the next-step ruling and distance from the overall goal of autonomous, sustained scientific evolution.

If repository access is read-only in your environment, do not claim to have written anything. Return the review result in the available response channel and state that remote write-back was blocked.
