# AI Grading Rubric

A grading scale you invent will grade whatever you already believe, unless it is tested before use. This sheet is the mechanical test a home-made rubric must pass, and the discipline for using it afterward.

## Test the scale before using it

1. **Anchor cases.** Cases with known-correct scores, spanning the scale. The rubric must reproduce those scores. A rubric that cannot score its own anchors cannot score anything else.
2. **Monotonicity.** Improving any single dimension, others held fixed, must never lower the total. If it can, the scale punishes quality somewhere and will be gamed or ignored.
3. **Impossible combinations.** Some score combinations should not occur — maximum originality with zero correctness, perfect evidence with no sources. If the rubric happily produces them, its dimensions are not measuring what their names say.
4. **Honesty.** The scale must be able to produce a bad score for work you like and a good score for work you dislike. Test it on both before trusting it on either.
5. **Repeatability.** The same work graded twice, in fresh contexts, lands within a stated tolerance. The same scale giving materially different scores on two applications means the scale is broken, not that the work is ambiguous.

## Use the scale without fooling yourself

- **Freeze a verified scale.** Changing weights or dimensions mid-stream means re-verifying, and re-grading or clearly versioning everything graded under the old scale.
- **Grade against the original request**, not against effort, length, or how impressive the process looked.
- **Separate the dimensions in the report.** A single total hides which dimension failed; the fix lives in the dimension.
- **State what the score does not measure.** Every rubric has a blind side; naming it is part of the grade.
- **Record scores for later calibration.** When outcomes arrive, compare predicted quality against what actually happened. A rubric never checked against outcomes is a taste instrument with numbers on it.
- **Beware the too-neat fit.** Parts that sum suspiciously perfectly to the total usually mean the total was chosen first and the parts fitted to it.
