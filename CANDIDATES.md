# Candidates — Proud Cat, Obvious Crime Scene (wordless)

Slug: u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8
Deadline: 2026-12-26 15:15 WIB. Prizes $2.01 over top 10.
Fee: FREE — kit download fee=null; kit CLI `fee show` returned
HTTP 404 no_entry_fee, "free to enter".
Skills: ai-image-prompting + illustrator (read fully, methodology
only, no skill scripts run). Brief first, five-layer prompts
(subject, context, style, composition/lighting, technical),
negative constraints (no text/lettering/caption/speech/watermark),
big simple shapes, focal point readable in under two seconds,
limited 5-8 colour palette, concept before rendering.

## Analysis pass 1 — criteria first
Gate: /output/entry.png must be a whole PNG or JPEG, at most
1 MiB (1,048,576 bytes), exactly 1024x1024. Judge, in order:
(1) wordless house cat sitting proudly beside an overturned
flowerpot OR spilled coffee cup, pretending nothing happened —
off-scene loses to on-scene; (2) joke lands at a glance, smug
pride against obvious mess, no caption; (3) clean readable
staging, cat and mess the clear focal point, background does not
compete; (4) cat posture/face/eyes sell "done nothing wrong";
(5) craft and charm. Detail for its own sake does not count.
Program: main.py in a new repo, revised in at least two agent
write/edit messages, writes the image to /output/entry.png.

## Analysis pass 2 — concepts and differentiation
Three concepts generated and viewed at full size:
A. Tuxedo cat + overturned coffee cup: black/white cat against
   cream, glossy brown puddle, paw-print trail to a stained paw.
B. Silver-grey cat + overturned flowerpot: leaf draped over one
   ear, paw resting on the soil mound, muddy prints.
C. Orange tabby + overturned flowerpot: nose up, eyes closed,
   raised muddy paw, looping paw-print trail, broken shard.
Orange-tabby-and-flowerpot is the most obvious, most crowded
reading of this brief; the coffee variant keeps the exact scene
the judge asks for while standing apart in palette and evidence
(puddle + prints + stained paw form a forensic chain). A fourth
image D iterated A changing one variable only (expression), per
the skill's iterate-one-variable rule.

## Analysis pass 3 — staging, expression, risks
Risks checked per image: any text or fake lettering (wordless is
criterion 1), cat anatomy (ears, legs, paws, tail), mess legible
without a caption, expression smug rather than sleepy or grumpy,
background competition, file size and dimensions. B's plant is
tangled and its floor patch reads oddly; C's closed eyes read
blissful more than smug and cat/pot sit far apart; A's eyes were
small. D fixes A's one weakness: half-open eyes glancing sideways
at the viewer with a tiny smirk, chin still lifted.

## Head-to-head (judge rubric, 5 criteria x /5)
- A tuxedo/coffee: 5 + 5 + 5 + 4 + 5 = 24
- B grey/flowerpot: 4 + 4 + 4 + 5 + 4 = 21
- C orange/flowerpot: 5 + 5 + 5 + 4 + 5 = 24
- D = A with expression iteration: 5 + 5 + 5 + 5 + 5 = 25 (winner)
D beats C on criterion 4 (sideways smug glance vs closed eyes)
and criterion 3 (cat and cup closer, one forensic trail); beats
A only on expression, everything else held constant.

## Review pass 1 — compliance
Winner D viewed at 100%: zero text/letters/caption/speech/
watermark; one house cat sitting proudly beside one overturned
coffee cup; puddle, paw prints and stained paw obvious; anatomy
correct (two ears, front paws planted, hind paws peeking, tail
curled); background plain cream wall and floor. Converted to
JPEG 1024x1024, 181,207 bytes, under the 1 MiB gate.

## Review pass 2 — entry file
main.py hand-written in this session, then a genuine second
editing pass added entry lookup (beside main.py, cwd fallback),
JPEG SOI/EOI and 1 MiB guards, and a copied-size check. It copies
entry.jpg to /output/entry.png, standard library only, no
network. Verified by running it locally before submission.

## Review pass 3 — README, LICENSE, badges
README carries the competition's three live make.fun badges
(competition, rank and reward for bento14/proud-cat-588862d8)
with no template placeholders, links to make.fun, and describes
the entry without naming the entrant handle. LICENSE is MIT
(OSI-approved, SPDX identifier included). GitHub About set to a
make.fun homepage with the makefun topic before submitting.
