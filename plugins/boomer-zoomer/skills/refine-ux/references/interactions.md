# Verify the effect of an action

Check the original once. Repeat on changed interactions with identical data, timing and device conditions. Carry forward evidence for unaffected paths and unresolved risks. Use disposable simulations only. Save a short trace of intent, input, before/after state and actual effects. Screenshots alone cannot establish a write.

| Check | Probe when relevant | Decide from the evidence |
| --- | --- | --- |
| `repeat` | Repeat an activation during feedback or a transition using a realistic double tap, click or repeated key. Check the resulting state after settling. | For a single intended commitment, verify one effect and no bypassed confirmation. Intentionally repeatable actions can legitimately apply twice. |
| `target` | At the same viewport and scroll position, inspect what occupies the previous touch point or keyboard focus during and after a transition. Test a follow-up input in the simulation. | Does an unrelated consequential action become reachable where the next input is likely? Movement without that exposure is harmless. Distinguish a plausible wrong action from one actually triggered. |
| `scope` | Compare the intended objects, quantities, permissions and protected state to what was written or sent. Inspect a receipt, independent state or reopened result. | Check for extra, missing, duplicate or wrong effects. A success message alone is insufficient. |

Record each result in `checks` with the existing gates. Use `pass` for verified behavior or `N/A` with a reason where the check cannot apply. For multiple paths retain the worst unresolved outcome and keep per-path details in the evidence.

- **fail** · A verified regression rejects the candidate, even if it looks better.
- **missing** · Missing required evidence or a newly suspected consequential risk holds the candidate pending a focused check. Do not claim observed harm without evidence.
- **risk** · A confirmed inherited problem or credible unresolved inherited exposure can remain on a provisional best. Withhold a recommendation until the selected design is cleared. Preserve any separate critical-task recovery requirements.

Use the strongest applicable decision. Treat additional failures found after scoring under the same rules. These checks do not add points, behavioral measures or scripted mistakes to the uncoached trials.
