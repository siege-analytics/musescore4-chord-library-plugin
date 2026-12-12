# Benson and Farrell, Vol. 7: linked source summaries

`learning-evidence.json` is an editorial sidecar for `benson` / `method-vol-7-blues-ideas`. It rebuilds the reading map from the correct volume. The old chapter map repeats Vol. 6's Giant Lines structure and stops at PDF p. 145, between fast choruses 17 and 18. This sidecar leaves that legacy output intact for comparison. It does not change anything the engine loads.

## Edition and source map

The title and credits on PDF p. 15 name *The George Benson Method, Volume 7: Ultimate Advanced Blues Ideas*, by George Benson and Peter Farrell, copyright 2020, Jupiter Musical Group. The previous corpus config says 2019. The 227-page PDF matches the corpus run's extracted layout text page for page. The printed contents (PDF p. 17) and section headings determine the map below. The Part 2 and Part 3 score headings name both major and minor seventh chords where their contents entries mention only major seventh chords.

| Reading section | PDF pages | Printed pages |
| --- | ---: | ---: |
| Cover, introductions, credits | 1–15 | Unnumbered |
| Reader guide, contents and notation key | 16–18 | Unnumbered |
| Organizing the Blues Studies | 19–25 | 1–7 |
| Major Blues Form, Part 1 | 26–63 | 8–45 |
| Major Blues Form, Part 2 | 64–97 | 46–79 |
| Major Blues Form, Part 3 | 98–126 | 80–108 |
| Major Blues Chorus Ideas divider | 127 | 109 |
| Fast Blues Chorus Ideas | 128–148 | 110–130 |
| Medium Blues Chorus Ideas | 149–169 | 131–151 |
| Slow Blues Chorus Ideas | 170–226 | 152–208 |
| Back cover | 227 | Unnumbered |

Each tempo has 20 numbered examples. Fast and medium examples each fill one page. Slow examples run two or four pages; `chorus_index` groups all continuation pages with their opening page. Printed numbers were checked separately rather than inferred from the old map. Unnumbered pages use `null`.

## Follow a claim to the page

1. Start with a theme under `master_profile`. `evidence_blocks` points to the supporting prose, caption or notation locator. The profile covers this coauthored volume only.
2. Follow the theme's `derived_from` to the relevant chapters, or start from the book summary and choose a chapter. Chapter records include the verified subsections and their page ranges.
3. Follow the page IDs to `pages`. Each included page links to its source blocks; each block names an area or paragraph and carries both page locators. The separately signed reader guide is attributed to Farrell. The biography, testimonials and acknowledgments do not support instructional claims.

The method asks the player to isolate the opening, middle and closing parts of the blues, then to choose and recombine material from the model choruses. The join is part of the exercise: drop or change a line if needed, leave room at the turnaround, and listen to how an early entry or late resolution works against the backing harmony. The score's short phrase labels serve as topic locators, not proof of how a recording sounds.

## Limits

- Original summaries only. This sidecar does not include scans, source text, exact note or rhythm sequences, tab, fingering or picking data.
- `source_note` records disagreements in the edition rather than silently resolving them. For example, PDF p. 85 / printed p. 67 ends an Emaj7 discussion by naming Amaj7, and PDF p. 123 / printed p. 105 gives different substitution pairs in its chart and prose. These are not safe inputs for a rule without further review.
- No registry, coaching, rules or evaluator changes. The provisional themes describe what this book teaches, not what Ellington can detect in someone's playing.

Coverage checks: 227 page records; 208 consecutive printed page numbers; 16 non-instructional exclusions; 31 subsection ranges; 60 choruses across 96 score pages; unique IDs and complete references from blocks through book and profile.
