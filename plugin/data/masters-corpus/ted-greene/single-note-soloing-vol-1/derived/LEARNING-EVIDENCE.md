# Jazz Guitar Single Note Soloing, Vol. 1: Reading notes

Ted Greene's first volume joins three skills: hearing which notes fit the harmony, finding them on the guitar, and turning them into a phrase. These notes follow the book's path from intervals and chord formulas to phrasing, chord-scale choices and three altered-dominant sounds.

[Open the structured reading notes](learning-evidence.json).

## Coverage and navigation

- All 137 leaves of the consulted scan are included. Physical pp. 1–3 are unnumbered; physical pp. 4–137 are printed pp. 1–134. The Volume II contents on physical p. 4 are a preview, not part of this volume's lessons. The title leaf records a 1978 copyright and ISBN 978-0-7692-0972-2; the publication year of the scanned edition is not verified.
- Each leaf has an independent page summary. Its 765 source blocks distinguish 225 prose paragraphs or teaching points, 224 score groups, 171 captions, 119 charts, 25 references and one notation illustration. Charts and examples are described, not transcribed.
- The seven numbered chapters are represented by eight section records since Chapter III has separate slurring and tempo sections. Three more records cover front matter, the introduction and the approach notes. Physical pp. 6 and 42 each span two sections; `block_evidence_by_page` gives the exact evidence for each.
- The book summary links to all 11 records. The four master themes are provisional readings of this volume, not claims about all of Greene's teaching.

## Corrections to the legacy reading

Page numbers in this section are printed folios.

| Legacy reading | What the source supports |
|---|---|
| Chapter I introduces major Group 1 compatibility; Chapter II is only notation. | Chapter I explains scales, intervals and chord formulas. Chapter II has prose on major Groups 1–3, fingering, listening and sustained notes (pp. 7–15, 33–35). Group 1 includes added ninth and sixth/ninth among other forms. Major and Lydian are common choices, not an exhaustive list. |
| Chapter III introduces the dominant seventh scale. | Chapter III contains slurring and tempo (pp. 36–40). Chapter IV introduces dominant seventh (p. 41), then contrasts third-bearing and suspended sounds. The p. 59 guidance separates passing from sustained notes and asks players to listen to the actual voicing. |
| The hammer-on direction is a permanent scale-tone rule, or the text bans standalone hammer-ons. | The scale-tone instruction is for the exercise at this stage. The separate discussion gives a grace-note exception to Greene's observation about usage. The trill can hammer to a half step, whole step or more above its main note (p. 38). |
| Minor seventh and overtone dominant are introduced in IV; Chapter V teaches altered scales. | Chapter V introduces minor seventh (p. 67). Chapter VI introduces overtone dominant and the upper-triad hearing exercise (pp. 82–83). Chapter VII introduces the three altered types and keeps overtone dominant distinct in this teaching scheme (pp. 94–95). |
| Type 2 either requires or rules out a sharp-ninth chord; the Type 3 fifth and fourth can be treated as fixed across all examples. | The Type 2 scale does not contain a sharp ninth, but Greene allows it by ear over two named sharp-ninth chord types and prefers Type 3 there. Type 3 includes a natural fifth; another note allows a natural fifth low in certain chords containing a lowered thirteenth (p. 95). The Type 3 fourth/eleventh is marked as an option in the diagram on p. 100. |
| The Type 3 substitution reads `D49`; a p. 131 arrow substitutes the sharp ninth for a natural ninth. | The former is `DΔ9`, an accompaniment option for D six-nine (p. 105). The latter marks G-flat, the flat ninth over F, as an alternate or addition to the sharp ninth in the arpeggio material (p. 131). Neither is a general voicing rule. |
| Every run should be repeated an octave higher, and Area 5A follows Area 5. | Same-position octave directions attach to selected phrases (e.g., pp. 119–121, 124–125, 130). Area 4A has no Type 3 (p. 118). Later studies are Areas 6, 7 and 7A, followed by higher-register arpeggios (pp. 123–134). |

The checked-in rule records mix printed and physical coordinates. In the 46-row check, 28 cite the matching printed page, nine match only the physical leaf, and nine match neither. Twenty-three chapter numbers differ from the source and one item is in front matter rather than Chapter I. The original review counted these mismatches against the legacy file. The draft rule revision below corrects the stored locators and removes unsupported general-purpose actions from the executable list.

## Provisional master themes

1. Hear a melodic note against the actual chord, and distinguish a passing note from an ending.
2. Build multiple fretboard routes from the same root and sound before relying on position shifts.
3. Change attack and rhythmic feel without losing the principal note or the pulse.
4. Keep the progression steady when comparing new colors, then try the same idea in another key.

The draft changes the rule source record only; existing chapters, summaries, runtime code, published bundles and app behavior are unchanged. This sidecar contains no scan, copied prose, diagram transcription, notation, tablature or private voicing data.

Related: #527, #638, #639.

## Draft rule changes

The rule file now uses one-based physical PDF pages in `source_page` and separately records printed folios, chapter labels and block IDs. Of 46 legacy records, 18 retain their existing decision fields; 28 become source-linked `source_review_notes` outside `engine_rules`. This preserves the lesson without presenting a local exercise, optional practice instruction or historical description as an executable constraint. No new runtime predicates or action fields were invented.

- Printed p. 59: third/eleventh placement is a listening guide, not a rule requiring either pitch. Runs with both or neither may work over either dominant group.
- Printed pp. 105, 111 and 131: use D major ninth as a local alternative for D6/9; treat the fingertip reminder as local; treat the flat ninth as a replacement for or addition to the sharp ninth in the marked arpeggio. These three examples are not generic voicing rules.
- Printed p. 94: membership requires at least one named alteration, not all four; specific scale types still have distinct compatibility.

JSON Schema and source-block checks verify the file structure, relative locators and partition. A content review is still distinct from consumer tests or deployment. Do not infer that a retained decision field has been tested in the app.
