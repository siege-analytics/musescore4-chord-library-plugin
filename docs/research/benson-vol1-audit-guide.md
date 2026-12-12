# Benson Method Vol. 1 - audit guide (all seven instructional chapters)

This editorial sidecar records a paragraph-level source audit of chapters 1-7 of *The George Benson Method, Vol. 1: Chord Construction & Beginning Harmony* (George Benson & Peter Farrell, 2019, Jupiter Musical Group Ltd.). It is an editorial aid: no active rules, systems, engine payloads, legacy maps or profiles are changed anywhere in this pass.

## What was checked

- **Source identity.** Private 2019 scan, 319 PDF leaves. PDF 20-318 = printed 1-299; PDF 1-19 are unnumbered front matter; PDF 319 is the back cover. Printed page = PDF page - 19 throughout the instruction body.
- **Source-checked (303 leaves, 687 original summary blocks):** the reader guide (PDF 16), contents (PDF 17-18), notation key (PDF 19), and all seven chapters (PDF 20-318 = printed 1-299). The review used page images to check prose, charts, captions and diagram groups, with targeted pitch checks only. No instructional leaves remain structural-only.
- **Front and back matter:** PDF 1-15 and 319 inventoried from layout overviews, not paragraph-audited.

## How to read the files

- [Page and paragraph checkpoint](benson-vol1-paragraph-page-checkpoint.json) - one record per PDF leaf (319 total). `review` states the level of checking for that page. Blocks carry type, locator and summary; block types include prose, list, chart, diagram, score, annotation, reference and divider.
- [Chapter map](benson-vol1-chapter-map.json) - seven chapters with dual printed/PDF coordinates and per-section `audit_status`. Subsection starts come from the source contents pages.
- [Editorial and rule-comparison log](benson-vol1-active-discrepancies.md) - two separate lists: source-internal caveats (the book vs. itself) and observations against the develop master snapshot. Nothing in it has been applied to active records.

## Diagram and score policy

Chord diagrams, fretboard grids and score examples on audited pages are inventoried, and their captions and surrounding prose are summarized. Individual notes, fingerings and grid positions are **not** systematically transcribed or verified; explicitly logged spot checks are exceptions; where a page is mostly diagrams (e.g., printed 20-23, 37-41), the block record says so. The song-reference lists on printed 24 (PDF 43) are recorded as the book's mnemonic choices; their attributions were not independently audited against recordings or sheet music.

## Findings by chapter

The first three chapters lead from notation to keys. Across printed 1-41, five source-internal caveats are worth preserving in an editorial summary (clef count of "ten" vs. nine listed, the two-G-clef "grand staff" example, the unstated one-flat exception, pitch-class interval equivalences, and the diminished/augmented inversion tension between printed 35 and 36). Printed 42-65 add string-by-string inversion methods and the tetrad introduction. Printed 66-87 catalog tetrad shapes and inversions, largely in C, with some D examples to avoid open strings. Most chord types use separate root-position and inversion pages, with exceptions. The log distinguishes true pitch-set equivalences from voicing-only equivalences, and flags conflicting fourth-string Cm(maj7) interval captions on printed 81. Printed 88-89 open the Suspended Chords subsection, confirming the third-replacement rule and documenting the dominant-sus connection and printed 90 confirms the use of dominant-seventh shapes as guides. Printed 90-94 distinguish chord definitions from practical omissions in guitar voicings; printed 95-104 illustrate added-tone grips with the third retained and, in separately labeled groups, deliberately omitted. Printed 105-122 add extension families and their exceptions, fourth-string derivations, extension-specific skeletons, and tone-cluster practice. The source supports omitting the fifth in most thirteenth grips, but qualifies the raised-eleventh preference and distinguishes sixth-string-derived seventh/sixth basses from other fourth-string starting tones. The log records specific wording and label corrections, including the half-diminished formula on printed 63. Against the live profile, the 12th-fret mirror rule is supported as stated; the shapes-and-intervals rule likely overstates the guide-note anchor relative to printed 22; the no-inversions rule's symmetry rationale is explicit at printed 56, with a scope distinction for diminished triads at printed 45; and the chapter 7 bass-note reference confirms the later study protocol, with consistent groundwork at printed 41.

Printed 123-176 finish the chord chapter with ninths, elevenths, thirteenths and altered chords. Printed 134 illustrates four rotations of a fully diminished seventh as the rootless form of C7(b9). Printed 147 gives a specific natural-eleventh exception: six C7(add 11) captions retain both the major third and natural eleventh. Printed 159-160 and 167 show when a thirteenth grip retains its fifth; several other charts show named extensions missing from individual grips. The discrepancy log records specific cases where the group heading, string label or interval caption cannot be taken as a literal description of the diagram.

Printed 177-186 establish the two natural harmonic fields, the seven mode rotations and the four tone labels. For the editorial map, keep chord spelling separate from the source's degree shorthand, and distinguish identifying modal color from requiring it in a grip. The natural-minor chart's Gsus(b9) conflicts with the written G Mixolydian collection and with the earlier Gsus9 entry. Chapter 6 confirms the V-degree substitution catalog at printed 213.

Printed 187-222 give the harmonic-field practice sequence, nearby tetrad and extended grips, bass-string inversion studies, and the seven degree palettes. The chapter explicitly permits characteristic-color omissions and shows several exceptions to apparently categorical prose. The rule comparison separates verified practice advice and substitutions from the Dorian minor-sixth qualification, Phrygian voicing aliases, and the Locrian flat-ninth tension.

Printed 223-299 derive harmonic minor, melodic minor and harmonic major separately, then harmonize each into seven modes. Each group pairs charts with nearby grips, same-string inversions and degree palettes. The method treats these as color options over an existing progression, and repeats the practice sequence and optional-extension guidance for all three. The discrepancy log distinguishes genuine formula and caption errors from alternate voicings, chord roles and unresolved note-level questions.

## Remaining work

The paragraph/page audit covers all instruction. A systematic note, fingering or chord-diagram transcription and verification pass is not part of this checkpoint. The first 15 front-matter leaves and back cover were inventoried only. No active master, system or rule change is proposed in this package.

Related proposals: #648 (master evidence), #649 (selected legacy summary and locator edits), #650 (master profile), and #651 (separate Vol. 6 audit). This sidecar does not require those drafts to land first.
