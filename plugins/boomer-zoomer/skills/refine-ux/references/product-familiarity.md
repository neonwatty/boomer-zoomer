# Before design · Know what already exists

The coordinator owns this check. Use it for a product-backed mockup or an existing app. Keep the designer informed and the first-time tester unfamiliar. Never send the inventory, paths or previous design critiques to the blind roles.

1. **Save the original.** Preserve its assets and entry state. Record product revision, target user, screen, data and environment. For a new concept or unavailable product, mark external parity unverified and work from the supplied behavior. Do not widen the task into a product audit.
2. **Check the product revision.** A project can open on an unrelated branch. Compare the named feature and visible terms to the working revision. If they disagree, check relevant local branch names and recent work on that feature. Inspect a matching integration revision read-only with scoped `git show <ref>:<file>` or `git grep <term> <ref> -- <path>`. Do not switch branches or crawl sibling checkouts. Distinguish deployed behavior, implementation in progress and mockup assumptions. Cite the revision for each.
3. **Follow the goal across boundaries.** Walk the happy path and one interruption in the mockup. Trace the same intent in available product surfaces, from the preceding step to the next place work can be inspected, corrected, resumed or exported. Look for other entry points and product terms for the same action. Check the real component and its caller, tests, docs or captures when available. Distinguish reachable behavior from a dormant implementation. Use safe fixtures and read-only inspection. Note unresolved conflicts and entitlement, platform, rollout or sample-data differences.
4. **Write a short private inventory** in the run folder. Use one line per material capability. Cite enough evidence for the designer to verify each finding. Make uncertainty explicit. If there is only a mockup, document that limit once.
5. **Check each proposal against the inventory before building and again before promotion.** Identify the capability being changed, the actual friction and how users will still reach the existing outcome. If the proposal duplicates a downstream tool, improve its handoff or discoverability. Preserve the richer route. A reimplementation without new evidence of friction earns no credit.

| Relationship | What to do |
|---|---|
| Existing and represented | Preserve the end result, exceptions and safeguards. Reordering is allowed. |
| Existing but absent from this mockup | Identify the real destination. Keep deliberate boundaries. If an accurate comparison requires restoration, record a separate parity copy before scoring, retain the untouched original and disclose the difference. Never count restoration as a design gain. |
| Existing but hard to use | Name the observed problem and redesign how people use the capability. |
| Genuinely new | Record a product suggestion separately. Implement only if in scope. |
| Unverified or conflicting | Name the missing proof. Preserve the mockup contract and avoid claims about the shipping experience. Hold changes depending on disputed behavior. |

Suggested inventory row

```text
Intent | Mockup state | Product route and evidence | Relationship | Preserve / change / verify
Correct one item | Summary only | Details > Edit, item-view test | Existing elsewhere | Keep editing in Details, verify return to summary
```

If a separate parity copy is essential, store both files, identify the scored baseline plainly in the viewer and record the original-to-baseline differences outside the attempt count. Separate affected tasks in cross-run comparisons. Never silently promote a new requirement or overwrite iteration 0.
