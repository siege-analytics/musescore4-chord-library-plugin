# Van Eps Harmonic Mechanisms for Guitar, Volume 1: linked source summaries

`learning-evidence.json` is an editorial sidecar for the existing `van-eps` / `harmonic-mechanisms-vol-1` work. It does not replace the per-chapter distillations, the statement, or `systems-draft.json`. Nothing in this sidecar is loaded by the engine.

## Trace a claim

1. Pick a `master_profile.themes[]` entry. Follow `evidence_blocks` to its direct evidence, or `derived_from` to the contributing chapters, via the in-scope book.
2. Follow each chapter's `derived_from` to its page records, then the page's `derived_from` to the exact block. A block has a reading-order ID and a human locator naming the area of the page it summarizes.
3. Open the matching edition at the `pdf_page` or `printed_page`. Block summaries are paraphrases. Restate doubtful notation as unknown until it can be checked in the scan.

IDs are scoped to the work and edition. Preserve them for wording fixes. If a different scan has different pagination or a block split changes IDs, version the locator set and keep the old references available for existing reviews. Roll-ups carry child IDs, so you can reconstruct the evidence chain without publishing the book, OCR or notation.

## Scope

The sidecar indexes all 334 pages of the scan for this 1980 work. The December 2026 audit independently checked selected pages, and this sidecar carries the corrected JSON: fixed paragraph boundaries, rewritten paraphrases, labels and locators, one added worked-example paragraph at PDF p. 166, and wording corrections at PDF pp. 3, 32, 80, 159 and 325. The audit also screened every page for omitted instructional writing and checked the 62 pages whose claims depend on layout or notation against the scan images; both results are recorded under `audit` in the JSON. A full paragraph-by-paragraph review still remains after these targeted corrections. Notation staves, blockout charts and tables are meant to be located and described, not transcribed. The front matter carries a separately attributed appreciation by Charlie Menees, marked with `source_attribution` on its blocks.

The audit confirmed these scan boundaries: the second-inversion super/sub series runs PDF pages 229-244, the contrary-motion minor page (PDF 293) belongs to the chromatics-triads-arpeggios studies, and the blockouts chapter begins at PDF page 294.

PDF p. 24 / printed p. 18 intentionally belongs to two sections: the opening discussion ends at the top of the page, then Mighty Triads starts. In the corrected block map, the upper General Remarks panel at PDF p. 9 is one printed paragraph, not two; the inversion and order discussion at PDF p. 294 forms one paragraph, and the right panel separates the practice directions, voices/progression, and the closing reading reminder. PDF p. 298 keeps the second rationale for omitted markings separate. Printed p. 264 / PDF p. 270 is the Fifth Finger definition. It does not require string 7. Printed p. 259 / PDF p. 265 charts strings 1–6, including broken and divided sets.

The blockout charts are indexed by form, inversion order, key cycle and bass. Printed p. 292 / PDF p. 298 gives two reasons why these studies omit fingering and string-set markings: the earlier examples give the practical information, and the later studies invite multiple positions. Form A and B cycle counts are Van Eps's statements about the particular examples, not general mathematical rules.

For other works, reuse the same hierarchy: paragraph or source block → page → chapter → book → author profile. Aggregate at the author level only across works actually checked. The `master_profile` here covers this volume only; the 1939 Method sidecar is a separate unmerged PR (#630), and cross-book themes are not combined here. Preserve distinctions between author-specific prescriptions, general pedagogy and third-party commentary. Require attributable source blocks before combining cross-book themes.

## Promotion boundary

A human-reviewed, evaluator-supported rule can be promoted into the existing `engine-rules.json` contract with the canonical master/work IDs, rule ID, predicate, action, preference, source locator and falsifier. The review must distinguish an author's stated prescription from Ellington's proposed ranking or evidence threshold. A paraphrase is not a verbatim `anchor`.

The current recording comparator cannot establish timing/legato, polyphonic voice sustain, string-set mechanics or left-hand reach from this data. Keep those themes as research until the corresponding evidence/evaluator exists and passes positive, negative and abstention fixtures. Do not label this file as live coaching or use its historical physical-practice descriptions as health advice.
