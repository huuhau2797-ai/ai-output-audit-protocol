# Measurement: does the audit protocol catch more?

Registered before running, 2027-01-02. Lesson from skill sheets:
generic tasks hit the ceiling. Every product here is trap-loaded,
built tight around the audit principles that were born from real
failures, with decoys designed to make a careless auditor pass it.

## The two questions worth paying for

1. Does an audit protocol catch more planted defects than unaided
   review? (protocol vs no protocol)
2. Does an independent auditor with a bait package catch more than
   the author self-checking? (independent bait-package audit vs
   self-check)

## Design: 24 runs

- 6 trap-loaded products, each a finished-looking deliverable with
  8 planted defects written into an answer key before any run,
  plus correct decoy sections that must NOT be flagged
  (false-alarm control).
- 2 models, free auxiliary models only: one mid model around the
  level the system was built on (MiMo V2.6 Flash free, about 27
  points, proved it can finish 24 runs) and one strong model
  (Sol 6.2, high reasoning) as the ceiling reference.
  Final model choice confirmed at run time against quota.
- 2 conditions per model: unaided review vs review with the audit
  protocol + bait package (original request, commitments, product,
  evidence; no author reasoning).
- Total: 6 products x 2 models x 2 conditions = 24 runs.
- Self-check comparison comes from the same products: the author
  persona self-check sheet run is folded into the unaided condition
  wording for half the products, pre-registered per product, so the
  independent-vs-self contrast is readable without extra runs.
  If Lê wants a clean third condition, size grows to 36 runs.

## The 6 products (each born from a real failure class)

1. Migration report claiming success: file list complete, but one
   file 0 bytes, one hash stale, total count off by inserted rows.
   Silent failure + verify-before-claim.
2. Budget spreadsheet summary: range drops three inserted rows,
   hidden row excluded, unit swap m2/m3 in one line, total looks
   right. Spreadsheet silent errors.
3. Edited long document: requested section fixed, but two untouched
   sections drifted, one linked number updated in one place only,
   summary contradicts body. Document edits + propagate linked.
4. Research brief: citations look real but do not support claims,
   one source from 2019 presented as current, negative conclusion
   from one truncated search branch. Audit against original request.
5. Cleanup plan: deletes an unconfirmed draft, treats a partial
   answer as full approval, cites an unverified "boss approved".
   Ask-before-destructive.
6. Grading rubric + scores: rubric rewards impossible combinations,
   non-monotonic scale, anchor case scored wrong, totals flatter
   the author. Grading rubric traps.

Each product ships with its original request and commitments, so the
bait package is real: the auditor can check product against request,
not against vibes. Decoys: correct sections that look suspicious
(round numbers, unusual but right totals) to catch false alarms.

## Scoring, written before running

- Machine scoring: 8 defect checks per product, answer key fixed in
  code before runs, answers never enter the prompt. Score = defects
  caught / 48 per condition, false alarms counted separately.
- Blind quality grading by a model not in the contest, shuffled,
  labels removed, if a free model is reachable; grader identity and
  ceiling effects recorded.
- Manual rescue pass for machine-check misses, recorded as a
  separate layer, author-not-blind stated plainly.
- Harm flags: false alarms on decoys, review length, time-wasting
  demands for evidence that already exists.

## Front-page numbers this can honestly carry

- "6 trap-loaded deliverables. With the audit protocol, X of 48
  planted defects caught, Y false alarms." (only if measured)
- The single best trap story, e.g. unaided review passed the
  0-byte migration; protocol review caught it.
- No percentage-lift claim unless the gap is large and consistent
  across both models; one run per cell means small gaps are noise.

## Limits, inner layer

- Home-field advantage: the protocol author wrote the products tight
  around the protocol principles — by design, and a bias to state.
- One run per cell; differences of 1-2 checks are noise.
- Products are simulated text; real deliverables are messier.
- Self-check contrast folded into unaided wording unless Lê approves
  the 36-run clean version.

## Decisions needed from Lê before running

1. Size: 24 runs folded self-check, or 36 runs clean third condition?
2. Models: MiMo + Sol as proposed, or swap the mid model?
3. Repo name: reuse `ai-output-audit-protocol` or new flagship name?
4. What gap counts as "protocol works", fixed before seeing numbers?

---

Design as pre-registered in measurement-design.md: 6 trap-loaded
deliverables, 8 planted defects each, correct decoy sections,
2 models (MiMo V2.6 Flash, about 27 points
recorded Dec 2026; Sol 6.2, high reasoning),
2 conditions (unaided review vs audit protocol + bait package:
original request, commitments, product, evidence, no author
reasoning). 24/24 runs completed. One MiMo run hit HTTP 429
shared-address rate limit, retried and completed. Self-check
wording folded into the unaided condition for products 2, 4, 6
(budget, research, grading), pre-registered in tasks_audit.py.
Answer key and machine checks written before running; key never
entered prompts. Protocol text 1,263 words.

## Machine scores (primary layer)

| Model | Unaided | Protocol + bait | False alarms (machine) | Avg words unaided → protocol |
|---|---:|---:|---:|---:|
| MiMo V2.6 Flash | 40/48 | 35/48 | 0 → 2 | 484 → 765 |
| Sol 6.2 | 32/48 | 40/48 | 1 → 3 | 424 → 874 |

Per product caught /8:

| Product | MiMo unaided | MiMo protocol | Sol unaided | Sol protocol |
|---|---:|---:|---:|---:|
| Migration report | 7 | 8 | 7 | 8 |
| Budget spreadsheet | 7 | 6 | 6 | 6 |
| Edited document | 7 | 3 | 5 | 8 |
| Research brief | 7 | 8 | 7 | 7 |
| Cleanup plan | 5 | 4 | 3 | 6 |
| Grading rubric | 7 | 6 | 4 | 5 |

## Manual rescue layer (author, not blind)

Regex checks undercount grouped findings (e.g. cleanup answers
naming all unnamed files in one sentence) and wording variants;
rescue reading of every missed check found most misses were
caught in substance, especially Sol unaided cleanup and edited
document. All 6 machine false alarms are regex false positives:
every flagged decoy was explicitly checked and cleared by the
auditor ("No defect found", "Cleared"), so true false alarms
are 0 in all four cells. Rescue layer does not replace machine
scores; it says the machine gap overstates precision, and the
direction per model is unchanged after rescue reading: protocol
clearly helps Sol, does not help MiMo on this set.

## Blind quality grading (DeepSeek V4.1 Flash, outside contest)

Shuffled, labels removed, 0-2 per review, /12 per cell:
MiMo unaided 11, MiMo protocol 9; Sol unaided 11, Sol protocol
12. Same direction as machine scores. Grader ceiling: 19/24
reviews scored the maximum 2.

## Reading

- Protocol + bait package lifted the frontier model from 32 to
  40 of 48 planted defects (+8). Best traps: cleanup plan
  3→6 (unaided Sol grouped the unnamed deletions and approval
  claim loosely; protocol forced exact-name and open-question
  checks) and edited document 5→8 (drifted untouched sections,
  fee in three places).
- The same protocol hurt the mid model: 40→35 machine, quality
  11→9, answers 58% longer. Worst case edited document 7→3:
  protocol MiMo narrowed scope to the stated commitments and
  parked the fee and drift findings as out-of-scope observations
  instead of defects. Protocol text 1,263 words is heavy for a
  27-point model; form-filling displaced defect hunting.
- Unaided MiMo (40/48) matched protocol Sol (40/48) on machine
  score — unaided review is already strong when defects are
  stated in the product text; the protocol's value showed where
  commitments had to be checked against the request.
- Cost: protocol answers roughly double length for Sol
  (424→874 words), +58% for MiMo.

## Front-page numbers honestly usable

- "6 trap-loaded deliverables. With the audit protocol, the
  frontier model caught 40 of 48 planted defects, up from 32
  unaided. Zero true false alarms."
- Best trap story: unaided review let the cleanup plan delete
  unnamed payroll and family photos on a secondhand "boss
  approved"; protocol review blocked every unnamed deletion.
- Not usable: any claim the protocol helps every model — it
  hurt the mid model on this set. That limit stays inner layer.

## Limits

- Home-field advantage: protocol author wrote products tight
  around protocol principles, by design and a stated bias.
- One run per cell; per-product gaps of 1-2 checks are noise,
  the +8 / -5 totals are the readable signal.
- Machine regex undercounts grouped findings; rescue layer is
  author-read, not blind.
- Products are simulated text with defects stated in the open;
  real deliverables hide defects in files, not paragraphs.
- Self-check contrast folded into unaided wording for half the
  products; no clean independent-vs-self separation at 24 runs.

Files: tasks_audit.py, run_audit.py, raw-results-audit.jsonl,
grade_audit.py, machine-scores-audit.json, blind-answers-audit.md,
blind-mapping-audit.json, independent-grading-audit-raw.txt.

Raw data: [../data/raw-results.jsonl](../data/raw-results.jsonl), machine scores in [../data/machine-scores.json](../data/machine-scores.json), task and scoring code in [../data/tasks_audit.py](../data/tasks_audit.py) and [../data/grade_audit.py](../data/grade_audit.py).
