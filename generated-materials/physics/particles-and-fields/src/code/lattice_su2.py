"""Confinement from first principles: SU(2) gauge theory on a small lattice of space and time."""
from functools import reduce
import numpy as np

rng = np.random.default_rng(7)

def mul(a, b):
    """Multiply SU(2) matrices stored as four real numbers (a0 + i a.sigma)."""
    a0, a1, a2, a3 = a;  b0, b1, b2, b3 = b
    return np.stack([a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 - a2*b3 + a3*b2,
                     a0*b2 + a2*b0 - a3*b1 + a1*b3, a0*b3 + a3*b0 - a1*b2 + a2*b1])
dag = lambda a: a * np.array([1, -1, -1, -1]).reshape(4, 1, 1, 1, 1)
step = lambda a, d, n=1: np.roll(a, -n, d + 1)           # the same field, n sites further along d

def staples(U, d):
    """Sum of the open squares that would be closed by the link in direction d."""
    out = 0
    for e in range(4):
        if e == d: continue
        out = out + mul(mul(step(U[e], d), dag(step(U[d], e))), dag(U[e]))
        down = step(U[e], e, -1)
        out = out + mul(mul(dag(step(down, d)), dag(step(U[d], e, -1))), down)
    return out

def sweep(U, beta, parity):
    """Redraw every link from its exact distribution given its neighbours (heat bath)."""
    for d in range(4):
        for p in (0, 1):
            S = staples(U, d);  k = np.sqrt((S**2).sum(0));  here = parity == p
            a0 = np.zeros(k.shape);  todo = here.copy();  bk = beta * k
            while todo.any():                                   # Kennedy-Pendleton sampling
                r = 1 - rng.random((3, *k.shape));  w = rng.random(k.shape)
                y = -(np.log(r[0]) + np.cos(2 * np.pi * r[1])**2 * np.log(r[2])) / bk
                ok = todo & (w**2 <= 1 - y / 2);  a0[ok] = 1 - y[ok];  todo &= ~ok
            v = rng.normal(size=(3, *k.shape))
            v *= np.sqrt(np.clip(1 - a0**2, 0, 1) / (v**2).sum(0))
            U[d] = np.where(here, mul(np.concatenate([a0[None], v]), dag(S / k)), U[d])

def loop(U, R, T):
    """Average R x T Wilson loop: carry a colour round a rectangle and compare."""
    tot = 0
    for d in range(3):
        for e in range(d + 1, 4):
            side = lambda m, n: reduce(mul, [step(U[m], m, i) for i in range(n)])
            a, b = side(d, R), side(e, T)
            tot += mul(mul(a, step(b, d, R)), mul(dag(step(a, e, T)), dag(b)))[0].mean()
    return tot / 6

def start(L):
    U = np.zeros((4, 4, L, L, L, L));  U[:, 0] = 1
    return U, np.indices((L,) * 4).sum(0) % 2

if __name__ == "__main__":
    print("beta   small square W(1,1)   strong-coupling   W(2,2)    pull per spacing")
    for beta in (1.0, 1.6, 2.0, 2.3, 2.5):
        U, parity = start(8);  W = []
        for i in range(90):
            sweep(U, beta, parity)
            if i >= 30 and i % 3 == 0: W.append([loop(U, 1, 1), loop(U, 1, 2), loop(U, 2, 2)])
        w11, w12, w22 = np.mean(W, 0)
        chi = -np.log(w22 * w11 / w12**2) if w22 > 0 else np.nan
        print(f"{beta:.1f}    {w11:10.4f}   {beta/4:18.4f}   {w22:12.4f}   {chi:10.3f}")
