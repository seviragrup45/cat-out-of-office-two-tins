"""Cat's Out-of-Office.

Chosen from 24 candidates against the judge brief (a real cat
out-of-office auto-reply, funny, unmistakably a cat, fast punch,
fresh). Revision: the draft opened with "Dave returns Monday" and
wasted words on "Until then"; this version leads with the
auto-reply format itself, pins the return to Monday at nine, and
lands the triple escalation — promoted myself, demoted the dog,
approved my raise — on the concrete final punchline "two tins".
A gate guard refuses anything outside 1-200 characters or over
one line.
"""

import os

ENTRY = (
    "Out of office: Dave returns Monday at nine, so I have promoted "
    "myself, demoted the dog, and approved my raise—two tins."
)

assert 1 <= len(ENTRY) <= 200, len(ENTRY)
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
