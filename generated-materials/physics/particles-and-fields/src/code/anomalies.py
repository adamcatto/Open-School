"""Four sums that must vanish, or the Standard Model contradicts itself."""
from fractions import Fraction as F
from itertools import product

# name, hand (+1 left, -1 right), colours, weak partners, hypercharge
SM = [("Q_L", +1, 3, 2, F(1, 6)), ("u_R", -1, 3, 1, F(2, 3)), ("d_R", -1, 3, 1, F(-1, 3)),
      ("L_L", +1, 1, 2, F(-1, 2)), ("e_R", -1, 1, 1, F(-1))]

def sums(fields):
    return {"three hypercharges": sum(h * c * w * y**3 for _, h, c, w, y in fields),
            "weak, weak, hypercharge": sum(c * y for _, h, c, w, y in fields if w == 2),
            "strong, strong, hypercharge": sum(h * w * y for _, h, c, w, y in fields if c == 3),
            "gravity and hypercharge": sum(h * c * w * y for _, h, c, w, y in fields)}

for name, total in sums(SM).items(): print(f"{name:28s} {total}")
print(f"{'cubes without the quarks':28s} {sums(SM[3:])['three hypercharges']}")

# How special is this?  Try every set of hypercharges n/6 with |n| <= 12, with the electron at -1.
found = []
for n in product(range(-12, 13), repeat=4):
    if 3 * n[0] + n[3] or 2 * n[0] - n[1] - n[2]: continue    # the two easiest sums, to save time
    trial = [(f, h, c, w, F(k, 6)) for (f, h, c, w, _), k in zip(SM, n)] + [SM[4]]
    if not any(sums(trial).values()):
        found.append([str(F(k, 6)) for k in n])
print(f"\n{25**4:,} trials, {len(found)} solutions (Q_L, u_R, d_R, L_L):")
for f in found: print("  ", f)
