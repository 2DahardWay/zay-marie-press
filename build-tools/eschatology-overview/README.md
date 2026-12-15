# eschatology-overview (developer note, not shown to readers)

**WARNING: do not regenerate `eschatology.html` from `gen.py` without first reconciling the current hand-edited page.**
The generator is not currently authoritative for the live Eschatology page: the committed `eschatology.html` has been edited
by hand since `gen.py` was last run (for example, the Free list lost the Revelation map link when the page was regenerated for
comparison), and it now also carries the "How the Four Views Read Revelation" section (`rv-views.js`, `rv-views.css`,
`assets/rv/`, built by `build-tools/eschatology-revelation-views/`). Running `gen.py` would overwrite those edits.
Reconciling the generator with the page is separate maintenance work and has not been done.
