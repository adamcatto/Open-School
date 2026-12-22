"""Four sums that must vanish, or the Standard Model contradicts itself."""
from fractions import Fraction as F
from itertools import product

# name, colours, weak partners, hypercharge.  All written as left-handed fields.
SM = [("Q ", 3, 2, F(1, 6)), ("u^c", 3, 1, F(-2, 3)), ("d^c", 3, 1, F(1, 3)),
      ("L ", 1, 2, F(-1, 2)), ("e^c", 1, 1, F(1))]

def sums(fields):
    return {"three hypercharges": sum(c * w * y**3 for _, c, w, y in fields),
            "gravity and hypercharge": sum(c * w * y for _, c, w, y in fields),
            "weak, weak, hypercharge": sum(c * y for _, c, w, y in fields if w == 2),
            "strong, strong, hypercharge": sum(w * y for _, c, w, y in fields if c == 3)}

for name, total in sums(SM).items(): print(f"{name:28s} {total}")
print(f"{'without the quarks':28s} {sums(SM[3:])['three hypercharges']}")

# How special is this?  Try every set of hypercharges n/6 with |n| <= 12, with the electron at 1.
found = []
for n in product(range(-12, 13), repeat=4):
    if 3 * n[0] + n[3] or 2 * n[0] + n[1] + n[2]: continue    # the two easiest sums, to save time
    trial = [(f, c, w, F(k, 6)) for (f, c, w, _), k in zip(SM, n)] + [SM[4]]
    if not any(sums(trial).values()):
        found.append([str(F(k, 6)) for k in n])
print(f"\n{25**4:,} trials, {len(found)} solutions (Q, u^c, d^c, L):")
for f in found: print("  ", f)
