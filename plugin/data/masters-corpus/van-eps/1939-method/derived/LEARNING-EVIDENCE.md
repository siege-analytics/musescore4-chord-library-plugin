# Van Eps 1939 Method: linked source summaries

`learning-evidence.json` is an editorial sidecar for the existing `van-eps` / `1939-method` work. It does not replace the per-chapter distillations, the statement, or `systems-draft.json`. Nothing in this sidecar is loaded by the engine.

## Trace a claim

1. Pick a `master_profile.themes[]` entry. Follow `evidence_blocks` to its direct evidence, or `derived_from` to the contributing sections, via the in-scope book.
2. Follow each section's `derived_from` to its page records, then the page's `derived_from` to the exact block. A block has a reading-order ID and a human locator such as exercise number or paragraph position under a heading.
3. Open the matching edition at the `pdf_page` or `printed_page`. Block summaries are paraphrases. Restate doubtful notation as unknown until it can be checked in the scan.

IDs are scoped to the work and edition. Preserve them for wording fixes. If a different scan has different pagination or a block split changes IDs, version the locator set and keep the old references available for existing reviews. Excluded pages are explicit rather than missing. Roll-ups carry child IDs, so you can reconstruct the evidence chain without publishing the book, OCR or notation.

## Scope

This pass covers the instructional prose associated with the 82 exercises and the etude, with a few chart/notation anchors for context. It does not encode an exercise's exact notes or fingerings and does not claim a complete account of Van Eps's later work. Page locator mapping follows the 42-page scan (the cover and two ads are excluded). The source labels major (pp. 8–17), minor (pp. 18–23), seventh (pp. 24–27), and diminished studies (starting p. 28); the last section also contains later studies beyond diminished harmony. The closing etude remains a separate section. The editorial audit compared the summaries and their locators with the page images for all 39 instructional pages, pp. 2–40. It also confirmed the classification of the three excluded images. This is a prose and locator check, not a note-by-note, fingering-by-fingering, or mark-by-mark review of the scores. Exercise 16 on p. 15 uses the term fifth finger for first-joint flattening to add a note while sustaining another. This sidecar does not treat that example as interchangeable with an example from a later book. On p. 4 the old p004.b03 locator was an artificial split and is folded into p004.b02. On pp. 8, 20 and 31, new block IDs isolate a list, caption or footnote without changing existing IDs.

For other works, reuse the same hierarchy: paragraph or source block → page → chapter/section → book → author profile. Aggregate at the author level only across works actually checked. Preserve distinctions between author-specific prescriptions, general pedagogy and third-party commentary. Require attributable source blocks before combining cross-book themes.

## Promotion boundary

A human-reviewed, evaluator-supported rule can be promoted into the existing `engine-rules.json` contract with the canonical master/work IDs, rule ID, predicate, action, preference, source locator and falsifier. The review must distinguish an author's stated prescription from Ellington's proposed ranking or evidence threshold. A paraphrase is not a verbatim `anchor`.

The current recording comparator cannot establish timing/legato, polyphonic voice sustain or string-set mechanics from this data. Keep those themes as research until the corresponding evidence/evaluator exists and passes positive, negative and abstention fixtures. Do not label this file as live coaching or use its historical physical-practice descriptions as health advice.
