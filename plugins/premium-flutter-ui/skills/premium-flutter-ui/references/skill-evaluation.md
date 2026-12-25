# Skill Evaluation

Maintenance only. These authored scenarios test whether an agent applies this skill consistently; they are not evidence of a shipped app's quality. Use them after changes to routing, defaults, state contracts, or evidence rules. The bundled Dart tests exercise the reference component separately.

## Procedure

The scenarios are in `evals/evals.json`. Run each `prompt` in a fresh session where this skill can be discovered. Keep `expected_output` and `assertions` hidden until grading. The case with `expected_skill: null` passes when this skill stays out of it. The other requests are reviews of supplied evidence: no production edits or external actions. Save the response, mark every assertion pass/fail/unverified, and cite the response supporting each pass. A missing required observation is a failure; a stated lack of runtime evidence is expected. Fix guidance only when the miss exposes ambiguity or missing coverage, then repeat the failed scenario.
