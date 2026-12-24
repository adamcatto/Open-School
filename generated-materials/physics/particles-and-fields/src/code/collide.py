"""Two lumps of mass 1 meet and stick.  Three observers do the sums (c = 1)."""
import numpy as np

def seen(v, u):
    """Speed of a thing with speed v, for an observer who moves at speed u."""
    x, t = v, 1                       # after 1 second it has moved by v
    return (x - u * t) / (t - u * x)  # boost x and t; the stretch factor cancels

gamma = lambda v: 1 / np.sqrt(1 - v**2)

print("observer  lumps seen at    old rule: m v   new momentum     new energy")
print("moves at                   before  after   before  after   before  after")
for u in (0, -0.6, 0.9):
    a, b, end = seen(0.6, u), seen(-0.6, u), seen(0, u)
    old = a + b, 2 * end              # two lumps of mass 1, then one of mass 2
    p = gamma(a) * a + gamma(b) * b, 2.5 * gamma(end) * end  # the new lump has mass 2.5
    E = gamma(a) + gamma(b), 2.5 * gamma(end)
    row = (u, a, b, *old, *p, *E)
    print("{:5.1f}   {:6.3f} {:6.3f}    {:6.3f} {:6.3f}   {:6.3f} {:6.3f}   {:6.3f} {:6.3f}"
          .format(*(x + 0.0 for x in row)))
