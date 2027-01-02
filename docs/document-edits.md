# Document Edit Verification

Editing one part of a long document silently drifts the rest: references renumber, summaries stale, indexes point at moved sections, a corrected fact survives uncorrected in three other places. This sheet is the discipline for edits that must not drift.

## Before editing

- **Identify the canonical source** for every fact the edit touches, and the value it currently proves. A value remembered from an earlier turn is unproven until it matches the source.
- **Search the whole document** for the fact, its old values, old names and likely wording variants — body, headings, summaries, indexes, appendices, captions.
- **Classify every location found**: live canonical source, live copy readers rely on, snapshot or closed record that must stay historical, intermediate artifact. The class decides the disposition; record both before editing.

## While editing

- **Only approved wording enters.** Recommendations inside an analysis are approved separately before being drafted into the product. Self-check the draft mechanically against the approved wording; unapproved additions are removed or submitted separately.
- **One fact, one home.** The edit lands in the canonical source; other places hold short pointers, not copies that can drift independently.
- **Record every change as location, before, after** — located the way the reader can find it. A summary sentence bundling ten changes hides the one that was wrong.

## After editing

- **Sweep again.** Rescan the whole surface for the old value, old name and stale references. Two places saying different things about the same thing means one place was not updated.
- **Check the structure**: section order, numbering, index entries, cross-references resolving to real targets, last line intact after any rebuild or merge.
- **Verify by reading back**, not by trusting the edit tool's success message. Size, hash and spot-reads of edited and neighboring sections.
- **Historical records stay historical.** A closed record describing what was true then is not updated to what is true now; it is labeled with its date. Rewriting history to match the present destroys the evidence trail.
- **Report only what was actually changed and verified**, and name what was not checked. An edit report that overclaims is the next drift's starting point.

---

# Propagate Linked Changes

Use whenever correcting or updating a multi-file package, restart set, index or linked documents — or reporting a status, count, version, destination or pointer that appears in more than one place. Every live copy in scope is found and updated; shared rooms, snapshots and closed records outside the named scope stay untouched; the whole surface is rescanned before delivery.

## Build the state ledger before editing

- List every settled fact the task touches before editing any file: each status, count, version, destination, pointer, file name and governing rule.
- Name one canonical source per fact and record the value that source currently proves. A value remembered from an earlier turn, or copied in another file, is unproven until it matches that source.
- Search the whole package for each fact, its old values, old names and likely wording variants — entry file, indexes, summaries and appendices, not only the file you plan to edit.
- Classify every location before giving it a disposition: live canonical source; live copy readers rely on now; restart or package copy the task names; shared room or snapshot taken for review at a point in time; closed or historical record; intermediate process artifact. Record the evidence for the class.
- Record every location with a disposition before editing: update, already correct, intentionally historical with its date, out of scope as snapshot or closed record, or intermediate material to keep out of the shared destination.
- Enumerate every finding from a review or external check in the same ledger. Never fix a subset silently.

## Update every live copy in scope, or explain why it stays

- Apply the settled value to every location marked for update, in the same task. A correction is not complete while another live copy still states the old status, count, version or destination.
- A linked mention is a reason to check a location, not permission to write to it. Do not add or update files in a shared room, snapshot or closed record the user did not name. Linked updates go to the live source and any live package copy in scope, nowhere else by default.
- Leave closed records untouched when later updates arrive. Once a task closes, its record is history; updating it rewrites history instead of keeping live state consistent.
- When a shared package is in scope, replace its current file in place. Do not add intermediate or change-note files there unless the manifest requires them; keep working material in the working area.
- When you cannot tell whether a destination is a live copy or a snapshot, and writing there would widen the task, leave it untouched and report it as excluded for the user to decide. Never resolve that doubt by uploading.
- Resolve every pointer you touch to a real file or section, and confirm the target says what the pointer claims.

## Rescan before delivery

- Search the whole surface again for old values, old names and stale pointers. The rescan is a separate pass after the last edit, not a memory of having edited.
- Report locations updated, locations intentionally left historical, and locations excluded — each with its reason. Silence about a location reads as oversight.
