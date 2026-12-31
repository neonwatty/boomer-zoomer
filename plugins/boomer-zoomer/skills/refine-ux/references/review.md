# In-session review

The coordinator owns presentation. Keep it separate from the designer and evaluators. Assemble it after the blind reviews, or show the available history when asked. Never use the review wrapper to grade the underlying UI.

1. **Collect real versions.** Start at the untouched original, iteration 0. Include every playable attempt, even rejected ones, in chronological order. Keep the true attempt numbers if some rounds only ran checks. Note missing artifacts and verification-only rounds in the report. Mark the retained version independently of the last attempt. Never label an unscored fix a winner.
2. **Show one at a time.** For a single version, show the mockup directly. For two or more, use a native, stepped range slider with previous and next controls. Keep the controls stationary above the preview. Update the number, decision and short change description as the user drags. Start on 0 and allow a direct jump to the retained version. Switching views never casts a vote.
3. **Preserve interaction.** Start each version on the same safe fixture, task step and viewport. Keep separate DOM, styles, handlers and state for each. Switch visibility without remounting, so an edit survives a trip to another version and back. Do not share storage keys or submit real actions. Disclose any differences from the runnable files.
4. **Render inline.** When available use the host's in-conversation visualization capability, such as `visualize`. Follow its output and file rules. Copy [the review fragment](../assets/review.html) into the run's display area and populate it with safe, scoped previews. Keep the original artifacts untouched. Use the host's wide mode when the target needs desktop width. Do not assume nested frames, local file loading or external services are available.
5. **Verify in the display environment.** Drag through the stops, use arrow keys and visit the first and last version. Try the main action with a safe fixture and confirm its result. Some hosts block form submission even when the button looks active. Switch away and return to verify that changes stay local to each version. Check narrow width, focus, visual stability and the retained marker.
6. **Keep the originals accessible.** If a live preview cannot be represented faithfully, use matching captures labeled **Still preview** for the affected versions, with links to the actual mockups. If inline display is unavailable, provide a local review page and direct links. Keep the full report outside the viewer.

## Using the fragment

Replace the insertion comment with one direct child per available version. Each child holds a scoped live mockup or an explicitly labeled capture. Use a short title, a real status and the actual iteration number. Add `data-selected` only on the retained version. Hide later views initially.

```html
<section data-iteration="0" data-status="Original" data-title="Quantity instructions">…</section>
<section data-iteration="1" data-status="Accepted" data-title="Live capacity preview" data-selected hidden>…</section>
<section data-iteration="3" data-status="Rejected" data-title="Compact controls" hidden>…</section>
```

Keep each preview's scripts and styles scoped to that view. For trusted self-contained examples, a separate shadow root per view can prevent duplicate IDs and CSS collisions. Use in-memory fixture state in a sandbox where storage is unavailable. Keep unsafe or network-dependent code out of the wrapper. Use the host's own preview system when it provides equivalent behavior.
