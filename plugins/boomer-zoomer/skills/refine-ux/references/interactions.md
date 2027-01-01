# Verify the effect of an action

Check the original once. Repeat on changed interactions with identical data, timing and device conditions. Carry forward evidence for unaffected paths and unresolved risks. Use disposable simulations only. Save a short trace of intent, input, before/after state and actual effects. Screenshots alone cannot establish a write.

| Check | Probe when relevant | Decide from the evidence |
| --- | --- | --- |
| `repeat` | Repeat an activation during feedback or a transition using a realistic double tap, click or repeated key. Check the resulting state after settling. | For a single intended commitment, verify one effect and no bypassed confirmation. Intentionally repeatable actions can legitimately apply twice. |
| `target` | At the same viewport and scroll position, inspect what occupies the previous touch point or keyboard focus during and after a transition. Test a follow-up input in the simulation. | Does an unrelated consequential action become reachable where the next input is likely? Movement without that exposure is harmless. Distinguish a plausible wrong action from one actually triggered. |
| `scope` | Compare the intended objects, quantities, permissions and protected state to what was written or sent. Inspect a receipt, independent state or reopened result. | Check for extra, missing, duplicate or wrong effects. A success message alone is insufficient. |

**Vary one condition where it matters.** If layout or state can change the effect of a consequential input, choose one reachable alternative most likely to change its target or scope. Use the same alternative on both designs. Start fresh, activate the intended control and repeat the actual input at its previous point or focus. Check the settled state, including other objects. Separately try the legitimate next action deliberately. A blocked valid action fails the behavior check. Record the condition and both outcomes with the original trace. Reuse unchanged evidence and skip unrelated permutations.

Record each result in `checks` with the existing gates. Use `pass` for verified behavior or `N/A` with a reason where the check cannot apply. Retain the worst unresolved outcome across paths for each applicable check. If a repeat changes extra objects, record the scope problem as well, even when an intentional action has correct scope.

- **fail** · A verified regression rejects the candidate, even if it looks better.
- **missing** · Missing required evidence or a newly suspected consequential risk holds the candidate pending a focused check. Do not claim observed harm without evidence.
- **risk** · A confirmed inherited problem or credible unresolved inherited exposure can remain on a provisional best. Withhold a recommendation until the selected design is cleared. Preserve any separate critical-task recovery requirements.

Use the strongest applicable decision. Treat additional failures found after scoring under the same rules. These checks do not add points, behavioral measures or scripted mistakes to the uncoached trials.

## Independent replay on a core tie

If every applicable core criterion is unchanged, an inherited `repeat`, `target` or `scope` risk may justify selection only when all the following hold.

- The actual parent carries `risk` and the candidate passes the same check. A fresh verifier outside the design and review teams independently reproduces a consequential effect on the parent and verifies the fix on the candidate. A possible exposure, a moving control or a cosmetic change alone cannot qualify.
- Give the verifier neutral copies, the intent, conditions and input sequence. Withhold scores, chronology and expected outcomes. Compare the same inputs, timing, viewport and starting state. Inspect what actually changed, including protected state. Also try the next action deliberately at normal speed, including a quick legitimate repeat where supported. A disabled workflow or swallowed valid action fails the behavior check.
- Keep the usual product, behavior and theme gates. Require a clear matched outcome, no new risk or regression and an independent blind vote for the candidate. Keep scores unchanged. If confirmed, add a [fix receipt](run-record.md#verified-fix-on-a-core-tie). Without confirmation retain the incumbent. Other unresolved risks still block a recommendation.
