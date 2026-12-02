"""Exhaustively determine the best cover made of simultaneous cyclic shifts of one rectangle."""
import ast
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
import re

state = Path(__file__).resolve().parent
statement = json.loads((state / "L-meta-10007.json").read_text(encoding="utf8"))["gap"]["statement"]
rows = ast.literal_eval(re.search(r"(\[[0-9, ]+\]) : List ℕ", statement)[1])
n = len(rows)
full = (1 << n) - 1

def rotate(mask, delta):
    delta %= n
    return ((mask << delta) | (mask >> (n - delta))) & full

def elements(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit

assert all(rotate(rows[0], i) == row for i, row in enumerate(rows))
differences = list(elements(full ^ rows[0]))
# Intersecting arbitrary sets of zero columns enumerates all closed column sets.
# Closing the row side of each resulting nonempty rectangle can only enlarge its translates.
columns = {full}
for row in rows:
    allowed = full ^ row
    columns.update({c & allowed for c in columns})

eligible = []
maximal = 0
for c in columns:
    if c == 0:
        continue
    r = sum(1 << i for i, row in enumerate(rows) if row & c == 0)
    if r == 0:
        continue
    maximal += 1
    if r.bit_count() * c.bit_count() < 2 * len(differences):
        continue
    if any(rotate(c, i) < c for i in range(1, n)):
        continue
    # All n cells at offset d have to be covered. If a base rectangle only
    # hits that offset once, every one of the n translates is required.
    hits = [r & rotate(c, -d) for d in differences]
    if min(s.bit_count() for s in hits) >= 2:
        eligible.append((r, c, hits))

results = []
for r, c, hits in eligible:
    # If two positions are the only hits at some offset, the corresponding
    # shifts cannot both be omitted, for any translate of this pair.
    gaps = set()
    for s in hits:
        pos = list(elements(s))
        if len(pos) == 2:
            d = pos[1] - pos[0]
            gaps.update((d, n - d))
    neighbors = [sum(1 << ((i + g) % n) for g in gaps) for i in range(n)]

    @lru_cache(None)
    def independence(mask):
        if mask == 0:
            return 0
        i = max(elements(mask), key=lambda j: (neighbors[j] & mask).bit_count())
        without = mask ^ (1 << i)
        return max(independence(without), 1 + independence(without & ~neighbors[i]))

    max_omitted = 1 + independence((full ^ 1) & ~neighbors[0])
    # Test the remaining small complements against every actual cell. Cyclic
    # symmetry permits fixing one omitted shift to 0.
    found = None
    for count in range(max_omitted, -1, -1):
        for tail in combinations(range(1, n), max(0, count - 1)):
            omit = (0,) + tail if count else ()
            if any((b - a) % n in gaps for a, b in combinations(omit, 2)):
                continue
            used = [t for t in range(n) if t not in omit]
            masks = [0] * n
            for t in used:
                for i in elements(rotate(r, t)):
                    masks[i] |= rotate(c, t)
            if all(v == full ^ row for v, row in zip(masks, rows)):
                found = {"base_rows": r, "base_columns": c, "omitted_shifts": omit,
                         "max_independent": max_omitted, "required_differences": sorted(gaps),
                         "minimum_translates": len(used)}
                break
        if found:
            break
    assert found
    results.append(found)

minimum = min([n] + [x["minimum_translates"] for x in results])
report = {"matrix_size": n, "nonempty_maximal_rectangles": maximal,
          "eligible_orbits": len(results), "minimum_single_orbit_cover": minimum, "orbits": results}
(state / "L-meta-10007.single-orbit.json").write_text(json.dumps(report, indent=2), encoding="utf8")
print("Maximal rectangles:", maximal, "eligible cyclic classes:", len(results),
      "class minima:", [x["minimum_translates"] for x in results], "overall single-orbit minimum:", minimum)
