#!/usr/bin/env python3
"""prime.py - terminal edition of The Prime Discovery visualizations.

Zero dependencies. Python 3.8+.

Usage:
  python prime.py digits            0x0 -> 9x9 multiplication table
  python prime.py diag [N]          anti-diagonal table, odds sum (default 20)
  python prime.py mod [N]           n mod d remainder table (default 20)
  python prime.py scorecard         Neilbert's ten numbers, verdicts
  python prime.py sieve [N]         Eratosthenes sieve up to N (default 100)
  python prime.py residue [m] [r]   prime residue classes mod m (default 30)
  python prime.py check <n>         prime lab for one number
  python prime.py                   this help
"""

import sys
from math import gcd, isqrt

# --- ANSI (disabled when not a tty or NO_COLOR set) ---
def os_environ_no_color():
    import os
    return "NO_COLOR" in os.environ


USE_COLOR = sys.stdout.isatty() and not os_environ_no_color()


def c(code, s):
    return f"\033[{code}m{s}\033[0m" if USE_COLOR else s


ACC = lambda s: c("33", s)      # amber
GRN = lambda s: c("32", s)      # green
RED = lambda s: c("31", s)      # red
BLU = lambda s: c("36", s)      # cyan
DIM = lambda s: c("2", s)       # dim
BOLD = lambda s: c("1", s)


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    if n >= 0:
        sieve[0] = 0
    if n >= 1:
        sieve[1] = 0
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return sieve


def cmd_digits():
    print(BOLD("The 0x0 -> 9x9 table - the ten fundamental digits"))
    print("   " + " ".join(f"{c:>3}" for c in range(10)))
    for r in range(10):
        row = " ".join(f"{r * c:>3}" for c in range(10))
        print(f"{r:>2} {row}")


def cmd_diag(n):
    target = n - 1
    print(BOLD(f"Anti-diagonal table 0..{n} - cells |c - r| where c + r = {target}"))
    print("    " + " ".join(f"{c:>4}" for c in range(n + 1)))
    hot_vals = []
    for r in range(n + 1):
        cells = []
        for cc in range(n + 1):
            v = abs(cc - r) if not (r == 0 and cc == 0) else 1
            hot = cc + r == target and cc > r
            txt = f"{v:>4}"
            if hot:
                hot_vals.append(v)
                txt = ACC(txt) if USE_COLOR else f"[{v}]"
            cells.append(txt)
        print(f"{r:>3} " + " ".join(cells))
    hot_vals.sort()
    s = sum(hot_vals)
    parity = "odd" if all(v % 2 for v in hot_vals) else "even"
    print(f"\nhighlighted: {hot_vals}")
    print(f"sum = {BOLD(str(s))}  ({parity} terms" +
          (", the perfect square 100" if s == 100 else "") + ")")


def cmd_mod(n):
    print(BOLD(f"Remainder table - cell (n, d) = n mod d, for 2 <= n, d <= {n}"))
    print("    " + " ".join(f"{d:>3}" for d in range(2, n + 1)))
    for row in range(2, n + 1):
        prime = is_prime(row)
        tag = GRN(" P") if prime else (RED(" C") if row in (9, 15) else "  ")
        cells = []
        for d in range(2, n + 1):
            if d >= row:
                cells.append("  .")
                continue
            m = row % d
            cells.append(RED(f"{m:>3}") if m == 0 else f"{m:>3}")
        print(f"{row:>3}{tag} " + " ".join(cells))
    print("\n" + DIM("P = prime (no zero remainder) - red = zero cells show factorization"))


def cmd_scorecard():
    print(BOLD("Neilbert's ten numbers, checked one by one"))
    print(f"{'#':>3}  {'number':>7}  verdict")
    for num in [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]:
        if num == 1:
            v = BOLD("unit - not > 1")
        elif is_prime(num):
            v = GRN("PRIME")
        else:
            f = next(d for d in range(2, num) if num % d == 0)
            v = RED(f"composite = {f} x {num // f}")
        print(f"{num:>3}  {num:>7}  {v}")
    print(f"{'-':>3}  {'2':>7}  {BLU('PRIME - missing from the list')}")


def cmd_sieve(n):
    sv = primes_upto(n)
    primes = [i for i in range(2, n + 1) if sv[i]]
    print(BOLD(f"Sieve of Eratosthenes up to {n}: {len(primes)} primes"))
    line = ""
    for i in range(2, n + 1):
        tok = ACC(f"{i:>3}") if sv[i] else DIM(f"{i:>3}")
        line += tok + " "
        if (i - 1) % 12 == 0:
            print(line.rstrip())
            line = ""
    if line:
        print(line.rstrip())
    print(DIM("amber = prime - dim = composite"))


def cmd_residue(m, r=None):
    sv = primes_upto(500)
    units = [x for x in range(m) if gcd(x, m) == 1]
    print(BOLD(f"Residue classes mod {m}"))
    print(f"prime-surviving classes (units): {{{', '.join(map(str, units))}}}")
    print(f"{len(units)} of {m} classes survive - {m - len(units)} eliminated by small factors")
    if r is None:
        # show distribution: count of primes <= 500 per unit class
        counts = {u: 0 for u in units}
        for p in range(7, 501):
            if sv[p] and p % m in counts:
                counts[p % m] += 1
        print("\nprimes <= 500 per class:")
        for u in units:
            print(f"  {u:>3} (mod {m}): {counts[u]:>2} primes")
    else:
        plist = [p for p in range(7, 501) if sv[p] and p % m == r]
        print(f"\nprimes <= 500 with p == {r} (mod {m}):")
        print("  " + " ".join(map(str, plist)) if plist else "  (none)")


def cmd_check(n):
    sv = primes_upto(min(max(n, 2), 10**7)) if n <= 10**7 else None
    p = n >= 2 and (sv[n] if sv is not None else is_prime(n))
    print(BOLD(f"prime lab: n = {n}"))
    print(f"  prime?      {'YES' if p else 'NO'}")
    print(f"  n mod 10    {n % 10}  ->  {['even','unit','even','unit','even','/5','even','unit','even','unit'][n % 10]}")
    m30 = {1, 7, 11, 13, 17, 19, 23, 29}
    if p and n > 5:
        print(f"  n mod 30    {n % 30}  ->  {'survives the sieve' if n % 30 in m30 else 'FAILS'}")
    elif n > 5:
        print(f"  n mod 30    {n % 30}")
    fac = []
    t = n
    d = 2
    while d * d <= t:
        while t % d == 0:
            fac.append(d)
            t //= d
        d += 1 if d == 2 else 2
    if t > 1:
        fac.append(t)
    print(f"  factors     {' x '.join(map(str, fac)) if fac else '-'}")


HELP = __doc__


def main(argv):
    if len(argv) < 2:
        print(HELP)
        return
    cmd, args = argv[1], argv[2:]
    try:
        if cmd == "digits":
            cmd_digits()
        elif cmd == "diag":
            cmd_diag(int(args[0]) if args else 20)
        elif cmd == "mod":
            cmd_mod(int(args[0]) if args else 20)
        elif cmd == "scorecard":
            cmd_scorecard()
        elif cmd == "sieve":
            cmd_sieve(int(args[0]) if args else 100)
        elif cmd == "residue":
            cmd_residue(int(args[0]) if args else 30,
                        int(args[1]) if len(args) > 1 else None)
        elif cmd == "check":
            cmd_check(int(args[0]))
        else:
            print(HELP)
    except (ValueError, IndexError):
        print("bad arguments - try: python prime.py")
        print(HELP)


if __name__ == "__main__":
    main(sys.argv)
