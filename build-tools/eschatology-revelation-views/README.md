# How the Four Views Read Revelation: build notes (developer-facing)

Source of truth: `revelation-four-views-production-data-v1.2.json` (made from v1.1 by `make_v1_2.py`; v1.1 is unchanged and is the audit trail).
`build.py <v1.2.json>` writes `assets/rv/rv-01.js` ... `rv-22.js`. It does no editorial cleanup.
`v1.1-to-v1.2-change-log.md` lists every source-data correction; each changed string is also kept in the v1.2 chapter `internalMetadata`.

## Display filter report
Removed filter rules (all 20 renderer-side substitution rules D1-D20, the whole-line drop D11, and citation rules C1/C2):
each corrected a defect in the v1.1 data and is now applied once, in `make_v1_2.py`, to the data itself. `build.py` has no rule list.

Remaining presentation transforms (all in `rv-views.js`):
1. `norm()`: capitalises the first letter of a line, and makes sure it ends in terminal punctuation (a trailing `;`, `,` or `:` becomes `.`; a line with none gets `.`). No word is added, removed or changed. Applied to the text-states, withholds, does-not-specify, overlap, differ and connection lines and to the reading, variation, scope and detailed-claim lines.
2. Verse span: the data holds "Revelation 12:1-4"; `build.py` drops the leading word and the page prints "Revelation " before it.
3. "Where Interpreters Differ": a line of the form "Question? Alt A / Alt B / Alt C." is shown as the question with a list of alternatives (split on the " / " separator). Joined back with " / " it equals the source line.
4. Card order, labels, the Revelation 20 note, headings and lead-in sentences are page chrome, not data.
