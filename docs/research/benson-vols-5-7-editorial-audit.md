# Benson and Farrell, Volumes 5 and 7: registry review

This review adds exact editorial corrections without duplicating the existing page and paragraph catalogs. The two private source PDFs match the corresponding archived layout transcripts byte for byte when extracted. The page counts, every printed folio, and selected score, diagram and prose details were checked against the editions. This is not a full verification of notes, tab, fingerings, recordings or app behavior.

| Volume | Edition checked | Printed / PDF leaves | Existing evidence | Registry proposal |
| --- | --- | --- | --- | --- |
| 5. Melodic Minor World, Bebop Scales & Symmetric Ideas and Concepts | 2019, credits on PDF 15 | Printed 1–413 / PDF 21–433 of 434 | [434-page catalog and hierarchy](https://github.com/siege-analytics/musescore4-chord-library-plugin/pull/636); [revised book summary](https://github.com/siege-analytics/musescore4-chord-library-plugin/pull/644) | 41 edits: [1](benson-vol5-registry-proposal-part-1.json), [2](benson-vol5-registry-proposal-part-2.json), [3](benson-vol5-registry-proposal-part-3.json) |
| 7. Ultimate Advanced Blues Ideas | 2020, credits on PDF 15 | Printed 1–208 / PDF 19–226 of 227 | [227-page catalog, hierarchy and 60-chorus index](https://github.com/siege-analytics/musescore4-chord-library-plugin/pull/635); [revised book summary](https://github.com/siege-analytics/musescore4-chord-library-plugin/pull/646) | 25 edits: [1](benson-vol7-registry-proposal-part-1.json), [2](benson-vol7-registry-proposal-part-2.json) |

The year is the audited edition's copyright, not a claim about first publication. Both title pages credit George Benson and Peter Farrell, and both volumes have source maps that differ from the inherited Volume 6 Giant Lines map. Existing drafts remain separate and unchanged.

## Volume 5: the shapes are guides, not conditions

The four chapters teach melodic-minor single lines (printed pp. 1–117), active and static scale use (118–130), bebop scales and block chords (131–160), and diminished and whole-tone symmetry (161–413).

- **Chord color and navigation.** Printed pp. 1–8 distinguish a chord-family example from a cadential altered dominant. The relative of A melodic minor has both F-sharp and G-sharp from C, so the collection is C Lydian augmented even though p. 2 says Ionian sharp five. The guide shapes on p. 4 do not strictly alternate. The two-guide instruction on p. 7 is for extended zone connections. The cadential pair drills on pp. 63 and 110 teach a way to find notes; p. 110 expressly calls it a suggestion. Do not read the source's no-avoid-note premise as independence from harmonic context: p. 8 offers two readings of D7 sharp eleven.
- **Giant Lines contamination.** References to static and active Giant Lines and to Chapters 6, 9–11 or 13 are not usable as Volume 5 sourcing. The candidates flag such entries, retain their identifiers for review and point back to the actual melodic-minor and cadence lesson instead. Do not transpose those entries into new rules under the old lookup labels.
- **Disagreeing parts of the edition.** Printed p. 59 / PDF 79 says ascending in the note but descending in the divider; the next page has descending openings. Printed p. 172 / PDF 192 includes B-flat among the dominant transpositions, but p. 196 distinguishes C–E-flat–G-flat–A from D-flat–E–G–B-flat as two starting families. The flat-two divider on p. 276 / PDF 296 uses the latter family while the contents repeats the former. On p. 314 / PDF 334, the prose says minor seconds and calls the figure dominant diminished, but the figure shows the C whole-tone collection and the worked sequence advances by whole steps. These conflicts should not become app rules.

## Volume 7: keep the backing, the substitution and the line separate

The book sets up the practice (printed pp. 1–7), isolates three parts of an F major-blues chorus (8–45, 46–79, 80–108), then assembles fast, medium and slow models (109–208). The 60 indexed examples comprise 20 per tempo. The slow choruses can occupy multiple pages.

- **Practice is adjustable.** Printed p. 7 suggests a medium backing track and offers 110 bpm as an example. Printed pp. 4–5 use a felt 1 and 3 to help with 2 and 4. Printed p. 80 recommends breathing near the next entry while allowing turnaround lines; p. 158 includes such material. Printed p. 21 qualifies the tempo of one particular Fmaj7-for-F7 option, not every use of that color.
- **Substitutions are local.** Printed pp. 35 and 69 describe economizing the implied ii–V–I sound in a superimposed line. That does not remove the backing track's V. On p. 67 / PDF 85 the Emaj7 option and paragraph opening disagree with the final Amaj7 label. On p. 105 / PDF 123 the chart and heading give F-sharp minor seventh–B7, the opening prose gives C-sharp minor seventh–F-sharp 7, and the rest of the explanation returns to F-sharp Dorian. Keep those contradictions explicit rather than standardizing an unverified substitution.
- **An example after the old cutoff.** Slow chorus 19 begins at printed p. 201 / PDF 219. The score places an altered-dominant line before F7, then marks Dorian bebop material over F7 and a Lydian color against B-flat 7. The labels locate these gestures; they do not claim the accompaniment changed to each named color chord.

## Applying the proposals

The 66 candidates record the previously committed value, the proposed value and both page coordinates. Forward replay and full reversal were tested against the pinned develop registry. They change only proposed edition metadata and editorial text. No key, active registry entry, engine payload or app behavior is changed. Where a key is misleading, its new text flags that mismatch but does not rename it. Treat the existing evidence and summary PRs as separate review inputs, not prerequisites to reading this draft.
