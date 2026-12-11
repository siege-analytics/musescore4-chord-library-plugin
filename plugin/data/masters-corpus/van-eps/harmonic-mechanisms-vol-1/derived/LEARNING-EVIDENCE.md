# Van Eps Harmonic Mechanisms for Guitar, Volume 1: linked source summaries

`learning-evidence.json` is an editorial sidecar for the existing `van-eps` / `harmonic-mechanisms-vol-1` work. It does not replace the per-chapter distillations, the statement, or `systems-draft.json`. Nothing in this sidecar is loaded by the engine.

## Trace a claim

1. Pick a `master_profile.themes[]` entry. Follow `evidence_blocks` to its direct evidence, or `derived_from` to the contributing chapters, via the in-scope book.
2. Follow each chapter's `derived_from` to its page records, then the page's `derived_from` to the exact block. A block has a reading-order ID and a human locator naming the area of the page it summarizes.
3. Open the matching edition at the `pdf_page` or `printed_page`. Block summaries are paraphrases. Restate doubtful notation as unknown until it can be checked in the scan.

IDs are scoped to the work and edition. Preserve them for wording fixes. If a different scan has different pagination or a block split changes IDs, version the locator set and keep the old references available for existing reviews. Roll-ups carry child IDs, so you can reconstruct the evidence chain without publishing the book, OCR or notation.

## Scope

This pass reviews all 334 pages of the 1980 Mel Bay scan against the page images. Prose is summarized paragraph by paragraph; notation staves, blockout charts and tables are located and described, never transcribed, and no text was invented for notation-only pages. The front matter carries a separately attributed appreciation by Charlie Menees, marked with `source_attribution` on its blocks.

Chapter boundaries in this sidecar were re-verified page by page against the scan and supersede the chapter labels from the earlier corpus run for this work. Notable corrections: the second-inversion super/sub series runs PDF pages 229-244, the contrary-motion minor page (PDF 293) belongs to the chromatics-triads-arpeggios studies, and the blockouts chapter begins at PDF page 294.

The `blockouts` charts (lettered forms A-L and numbered forms 1-11) are summarized as chart blocks with their stated inversion orders, key cycles and bass lines. Following the book's own instruction, no fingering or string-set markings are expected on those pages.

For other works, reuse the same hierarchy: paragraph or source block → page → chapter → book → author profile. Aggregate at the author level only across works actually checked. The `master_profile` here covers this volume only; the 1939 Method sidecar is a separate unmerged PR (#630), and cross-book themes are not combined here. Preserve distinctions between author-specific prescriptions, general pedagogy and third-party commentary. Require attributable source blocks before combining cross-book themes.

## Promotion boundary

A human-reviewed, evaluator-supported rule can be promoted into the existing `engine-rules.json` contract with the canonical master/work IDs, rule ID, predicate, action, preference, source locator and falsifier. The review must distinguish an author's stated prescription from Ellington's proposed ranking or evidence threshold. A paraphrase is not a verbatim `anchor`.

The current recording comparator cannot establish timing/legato, polyphonic voice sustain, string-set mechanics or left-hand reach from this data. Keep those themes as research until the corresponding evidence/evaluator exists and passes positive, negative and abstention fixtures. Do not label this file as live coaching or use its historical physical-practice descriptions as health advice.
