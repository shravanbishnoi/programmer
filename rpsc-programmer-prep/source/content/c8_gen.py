"""Code-generated questions. Every answer is computed, so it is correct by construction."""
import random, math, datetime, itertools
from lib import MCQS

R = random.Random(2026)
SEEN = set()

def add(tid, q, correct, distractors, exp):
    correct = str(correct)
    if q in SEEN:
        return
    ds = []
    for d in distractors:
        d = str(d)
        if d != correct and d not in ds:
            ds.append(d)
    if len(ds) < 3:
        return
    ds = ds[:3]
    opts = ds + [correct]
    R.shuffle(opts)
    SEEN.add(q)
    MCQS.append({"t": tid, "q": q, "o": opts, "a": opts.index(correct), "e": exp, "l": "gen"})

def near(x, spread=(1, 2, 3, -1, -2), mul=1):
    return [x + s * mul for s in spread]

# ---------------- Reasoning: series ----------------
def series():
    for _ in range(14):
        a, d = R.randint(2, 30), R.randint(3, 15)
        s = [a + i * d for i in range(6)]
        add("r-series", f"Find the next term: {', '.join(map(str, s[:5]))}, ?", s[5], near(s[5], (d, -d, 1, 2*d)), f"Arithmetic series, common difference {d}: {s[4]} + {d} = {s[5]}.")
    for _ in range(10):
        a, r = R.randint(2, 6), R.choice([2, 3])
        s = [a * r ** i for i in range(6)]
        add("r-series", f"Find the next term: {', '.join(map(str, s[:5]))}, ?", s[5], [s[5] + a, s[4] * (r + 1), s[5] - r, s[4] + s[3]], f"Each term × {r}: {s[4]} × {r} = {s[5]}.")
    for _ in range(12):
        a, k, c = R.randint(1, 6), R.choice([2, 3]), R.choice([1, 2, -1, 3])
        s = [a]
        for i in range(5):
            s.append(s[-1] * k + c)
        add("r-series", f"Find the next term: {', '.join(map(str, s[:5]))}, ?", s[5], [s[5] + 1, s[5] - 2, s[4] * k, s[5] + k], f"Rule: ×{k} then {'+' if c > 0 else '−'}{abs(c)}: {s[4]}×{k}{'+' if c > 0 else '−'}{abs(c)} = {s[5]}.")
    for _ in range(10):
        st, c = R.randint(1, 9), R.choice([0, 1, -1, 2])
        s = [(st + i) ** 2 + c for i in range(6)]
        add("r-series", f"Find the next term: {', '.join(map(str, s[:5]))}, ?", s[5], [s[5] + 2, s[5] - 1, s[5] + 11, (st + 6) ** 2 + c], f"Terms are n² {'+ ' + str(c) if c > 0 else ('− ' + str(-c) if c < 0 else '')} for n = {st}…{st+5}: {st+5}² {'+ ' + str(c) if c > 0 else ('− ' + str(-c) if c < 0 else '')} = {s[5]}.".replace("  ", " "))
    for _ in range(10):
        a, d0, dd = R.randint(1, 20), R.randint(1, 5), R.randint(1, 4)
        s = [a]
        for i in range(5):
            s.append(s[-1] + d0 + i * dd)
        diffs = [s[i + 1] - s[i] for i in range(5)]
        add("r-series", f"Find the next term: {', '.join(map(str, s[:5]))}, ?", s[5], [s[5] + dd, s[5] - dd, s[4] + diffs[3], s[5] + 1], f"Differences {', '.join(map(str, diffs[:4]))} increase by {dd}; next difference {diffs[4]} → {s[4]} + {diffs[4]} = {s[5]}.")
    for _ in range(8):
        a, da, b, db = R.randint(1, 10), R.randint(2, 6), R.randint(20, 40), -R.randint(1, 4)
        s = []
        for i in range(4):
            s += [a + i * da, b + i * db]
        add("r-series", f"Find the next term: {', '.join(map(str, s[:7]))}, ?", s[7], [s[7] + da, s[6] + da, s[7] - 1, s[7] + 2], f"Two alternating series: {s[1]}, {s[3]}, {s[5]} … change by −{abs(db)}, so next is {s[5]} {'−' if db < 0 else '+'} {abs(db)} = {s[7]}.")
    A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for _ in range(14):
        st, k = R.randint(0, 6), R.randint(2, 4)
        seq = [A[st + i * k] for i in range(5) if st + i * k < 26]
        if len(seq) < 5:
            continue
        ans = seq[4]
        dis = [A[(A.index(ans) + x) % 26] for x in (1, -1, 2)]
        add("r-series", f"Find the next letter: {', '.join(seq[:4])}, ?", ans, dis, f"Each letter moves +{k}: {seq[3]}({A.index(seq[3])+1}) + {k} = {ans}({A.index(ans)+1}).")

# ---------------- Reasoning: coding ----------------
WORDS = ["CAT", "DOG", "BOOK", "JAVA", "CODE", "DATA", "NODE", "LINK", "BYTE", "MOUSE", "TABLE", "QUERY", "CLASS", "INDEX", "PAGE", "ROUTE", "FRAME", "STACK", "LOGIC", "SERVER", "MODEM", "PIXEL", "CABLE", "VIRUS"]
def coding():
    A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    sh = lambda w, k: "".join(A[(A.index(c) + k) % 26] for c in w)
    rev = lambda w: "".join(A[25 - A.index(c)] for c in w)
    for _ in range(18):
        w1, w2 = R.sample(WORDS, 2); k = R.choice([1, 2, 3, -1, -2])
        ans = sh(w2, k)
        add("r-coding", f"If {w1} is coded as {sh(w1, k)}, how is {w2} coded?", ans, [sh(w2, k + 1), sh(w2, -k), sh(w2, k)[::-1] if sh(w2, k)[::-1] != ans else sh(w2, k + 2), sh(w2, k - 1)], f"Each letter is shifted {'+' if k > 0 else '−'}{abs(k)}.")
    for _ in range(10):
        w1, w2 = R.sample(WORDS, 2)
        ans = rev(w2)
        add("r-coding", f"In a code language {w1} is written as {rev(w1)}. How is {w2} written?", ans, [sh(w2, 1), rev(w2)[::-1] if rev(w2)[::-1] != ans else sh(w2, 2), sh(ans, 1), sh(ans, -1)], "Opposite letters: A↔Z, B↔Y … (positions add up to 27).")
    for _ in range(10):
        w1, w2 = R.sample(WORDS, 2)
        v = lambda w: sum(A.index(c) + 1 for c in w)
        add("r-coding", f"If {w1} = {v(w1)} (sum of alphabet positions), then {w2} = ?", v(w2), near(v(w2), (1, -1, 2, 3)), " + ".join(f"{c}{A.index(c)+1}" for c in w2) + f" = {v(w2)}.")

# ---------------- Reasoning: direction & ranking ----------------
def direction():
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20)]
    names = ["Ravi", "Sita", "Aman", "Neha", "Kiran", "Pooja", "Arjun", "Meera"]
    for _ in range(24):
        a, b, c = R.choice(triples)
        ex = R.randint(2, 9)
        nm = R.choice(names)
        ns, ew = R.choice(["North", "South"]), R.choice(["East", "West"])
        legs = f"{a + ex} km {ns}, turns and walks {b} km {ew}, then turns and walks {ex} km {'South' if ns == 'North' else 'North'}"
        add("r-direction", f"{nm} walks {legs}. How far is {nm} from the starting point?", f"{c} km", [f"{a + b} km", f"{a + ex + b} km", f"{c + 1} km", f"{b} km"], f"Net {ns}: {a + ex} − {ex} = {a} km; {ew}: {b} km. Distance = √({a}² + {b}²) = {c} km, towards {ns}-{ew}.")
    for _ in range(14):
        n = R.randint(25, 60); l = R.randint(5, n - 5)
        add("r-arrange", f"In a row of {n} students, Mohan is {l}th from the left. What is his position from the right?", f"{n - l + 1}th", [f"{n - l}th", f"{n - l + 2}th", f"{n - l - 1}th"], f"{n} − {l} + 1 = {n - l + 1}.")
    for _ in range(10):
        l, r = R.randint(5, 30), R.randint(5, 30)
        add("r-arrange", f"In a queue, Anu is {l}th from the front and {r}th from the back. How many people are in the queue?", l + r - 1, [l + r, l + r - 2, l + r + 1], f"{l} + {r} − 1 = {l + r - 1}.")

# ---------------- Numerical ability ----------------
def quant():
    for _ in range(10):
        a, b = R.choice([10, 20, 25, 30, 40, 50]), R.choice([10, 20, 25, 30, 40])
        net = a - b - a * b / 100
        f = lambda x: (f"{abs(x):g}% increase" if x > 0 else (f"{abs(x):g}% decrease" if x < 0 else "No change"))
        add("r-quant", f"A price is increased by {a}% and then decreased by {b}%. The net change is:", f(net), [f(a - b), f(-net) if net else "1% increase", f(a - b + a * b / 100), f(net - 1)], f"Net = {a} − {b} − ({a}×{b})/100 = {net:g}%.")
    for _ in range(12):
        P, Rr, T = R.choice([2000, 4000, 5000, 8000, 10000, 12000, 15000]), R.choice([4, 5, 6, 8, 10, 12]), R.choice([2, 3, 4, 5])
        si = P * Rr * T // 100
        add("r-quant", f"Simple interest on ₹ {P:,} at {Rr}% per annum for {T} years is:", f"₹ {si:,}", [f"₹ {si + P*Rr//100:,}", f"₹ {si - P*Rr//100:,}", f"₹ {P*Rr*T//10:,}", f"₹ {si + 100:,}"], f"SI = P·R·T/100 = {P}×{Rr}×{T}/100 = {si}.")
    for _ in range(10):
        P, Rr = R.choice([1000, 2000, 5000, 8000, 10000, 20000]), R.choice([5, 10, 20])
        A = P * (1 + Rr / 100) ** 2; ci = round(A - P, 2); si = P * Rr * 2 / 100
        add("r-quant", f"Compound interest on ₹ {P:,} at {Rr}% per annum for 2 years (compounded annually) is:", f"₹ {ci:,g}", [f"₹ {si:,g}", f"₹ {ci + P*(Rr/100)**2:,g}", f"₹ {round(A,2):,g}", f"₹ {ci - 10:,g}"], f"A = {P}(1 + {Rr}/100)² = {A:,g}; CI = {ci:,g}.")
        add("r-quant", f"The difference between compound and simple interest on ₹ {P:,} for 2 years at {Rr}% per annum is:", f"₹ {P*(Rr/100)**2:,g}", [f"₹ {P*Rr/100:,g}", f"₹ {2*P*(Rr/100)**2:,g}", f"₹ {P*(Rr/100)**2/2:,g}", f"₹ {P*(Rr/100)**2+10:,g}"], f"CI − SI = P(R/100)² = {P}×({Rr}/100)² = {P*(Rr/100)**2:g}.")
    for _ in range(12):
        cp = R.choice([200, 250, 400, 500, 600, 800, 1000, 1200]); p = R.choice([10, 12.5, 15, 20, 25, 30, -10, -20])
        sp = cp * (1 + p / 100)
        word = "profit" if p > 0 else "loss"
        add("r-quant", f"An article bought for ₹ {cp} is sold for ₹ {sp:g}. The {word} percentage is:", f"{abs(p):g}%", [f"{abs(p) + 5:g}%", f"{abs(p) - 2.5:g}%", f"{abs(sp - cp) / sp * 100:.2f}%".rstrip('0').rstrip('.') + "", f"{abs(p) * 2:g}%"], f"{word.title()} = {abs(sp - cp):g}; {abs(sp - cp):g}/{cp} × 100 = {abs(p):g}% (always on cost price).")
    for _ in range(14):
        a, b = R.choice([(10, 15), (12, 24), (20, 30), (15, 10), (6, 12), (18, 9), (20, 5), (24, 8), (30, 20), (12, 6), (40, 60), (8, 24)])
        t = a * b / (a + b)
        add("r-quant", f"A can finish a job in {a} days and B in {b} days. Working together they will finish it in:", f"{t:g} days", [f"{(a+b)/2:g} days", f"{t + 1:g} days", f"{abs(a-b):g} days" if abs(a - b) != t else f"{t+2:g} days", f"{t - 1:g} days"], f"Together = ab/(a + b) = {a}×{b}/{a+b} = {t:g} days.")
    for _ in range(12):
        L, v = R.choice([100, 120, 150, 180, 200, 240, 250, 300]), R.choice([36, 45, 54, 72, 90, 108])
        ms = v * 5 / 18; t = L / ms
        if t != int(t):
            continue
        add("r-quant", f"A train {L} m long runs at {v} km/h. How long does it take to cross a pole?", f"{t:g} s", [f"{t + 2:g} s", f"{t * 2:g} s", f"{L / v:.1f} s", f"{t + 5:g} s"], f"{v} km/h = {v}×5/18 = {ms:g} m/s; time = {L}/{ms:g} = {t:g} s.")
        P = R.choice([100, 150, 200, 250, 300])
        t2 = (L + P) / ms
        if t2 == int(t2):
            add("r-quant", f"A train {L} m long runs at {v} km/h. How long does it take to cross a {P} m platform?", f"{t2:g} s", [f"{t:g} s", f"{t2 + 5:g} s", f"{P / ms:g} s" if P / ms != t2 else f"{t2+3:g} s", f"{t2 - 3:g} s"], f"Distance = {L} + {P} = {L+P} m; speed {ms:g} m/s; time = {t2:g} s.")
    for _ in range(10):
        x, y = R.choice([(30, 60), (40, 60), (20, 30), (60, 90), (50, 75), (36, 45), (40, 50), (10, 15)])
        add("r-quant", f"A car travels from A to B at {x} km/h and returns at {y} km/h. The average speed for the whole journey is:", f"{2*x*y/(x+y):g} km/h", [f"{(x+y)/2:g} km/h", f"{2*x*y/(x+y)+2:g} km/h", f"{y - x:g} km/h", f"{2*x*y/(x+y)-3:g} km/h"], f"Average speed = 2xy/(x + y) = 2×{x}×{y}/{x+y} = {2*x*y/(x+y):g}.")
    for v in [18, 36, 54, 72, 90, 108, 126, 144]:
        add("r-quant", f"{v} km/h expressed in m/s is:", f"{v*5/18:g}", [f"{v*18/5:g}", f"{v/3.6+5:g}", f"{v/2:g}", f"{v*5/18+2:g}"], f"{v} × 5/18 = {v*5/18:g} m/s.")
    for _ in range(18):
        h, m = R.randint(1, 12), R.choice([0, 10, 15, 20, 25, 30, 35, 40, 45, 50])
        ang = abs(30 * (h % 12) - 5.5 * m); ang = min(ang, 360 - ang)
        add("r-quant", f"What is the smaller angle between the hands of a clock at {h}:{m:02d}?", f"{ang:g}°", [f"{abs(ang - 5):g}°", f"{ang + 10:g}°", f"{abs(30*(h%12) - 6*m) % 360:g}°" if abs(30*(h%12)-6*m) % 360 != ang else f"{ang+5:g}°", f"{360 - ang:g}°" if ang != 180 else "170°"], f"|30H − 5.5M| = |30×{h % 12} − 5.5×{m}| = {abs(30*(h%12) - 5.5*m):g}°; smaller angle = {ang:g}°.")
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    for _ in range(16):
        d = datetime.date(R.randint(1990, 2030), R.randint(1, 12), R.randint(1, 28))
        k = R.choice([1, 2, 3, 4, 5]); d2 = d.replace(year=d.year + k) if not (d.month == 2 and d.day == 29) else None
        if not d2:
            continue
        ans = days[d2.weekday()]
        others = [x for x in days if x != ans]
        R.shuffle(others)
        add("r-quant", f"{d.day} {d.strftime('%B')} {d.year} was a {days[d.weekday()]}. What day of the week was {d2.day} {d2.strftime('%B')} {d2.year}?", ans, others, f"Count odd days: each ordinary year adds 1 and each leap year (Feb 29 crossed) adds 2. Total shift = {(d2 - d).days % 7} → {ans}.")
    for _ in range(12):
        a, b = R.choice([(2, 3), (3, 5), (4, 5), (1, 2), (5, 7), (3, 4), (2, 5)]); tot = (a + b) * R.choice([100, 200, 500, 1000])
        add("r-quant", f"₹ {tot:,} is divided between A and B in the ratio {a}:{b}. B’s share is:", f"₹ {tot*b//(a+b):,}", [f"₹ {tot*a//(a+b):,}", f"₹ {tot//2:,}" if tot//2 != tot*b//(a+b) else f"₹ {tot//3:,}", f"₹ {tot*b//(a+b)+100:,}", f"₹ {tot*b//(a+b)-100:,}"], f"B = {tot} × {b}/{a+b} = {tot*b//(a+b)}.")
    for _ in range(10):
        n = R.choice([10, 15, 20, 25, 30, 40, 50, 100])
        add("r-quant", f"The average of the first {n} natural numbers is:", f"{(n+1)/2:g}", [f"{n/2:g}", f"{(n+1)/2+1:g}", f"{n*(n+1)/2:g}", f"{(n-1)/2:g}"], f"Average = (n + 1)/2 = {(n+1)/2:g}.")
    sums = {s: sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s) for s in range(2, 13)}
    for s in range(2, 13):
        from fractions import Fraction as F
        p = F(sums[s], 36)
        add("r-quant", f"Two fair dice are thrown. What is the probability that the sum is {s}?", str(p), [str(F(sums[s] + 1, 36)), str(F(max(sums[s] - 1, 2), 36)) if sums[s] > 1 else "1/18", str(F(1, 6)) if p != F(1, 6) else "1/12", str(F(s, 36))], f"{sums[s]} favourable outcomes out of 36 → {p}.")
    for n in [2, 3, 4]:
        from fractions import Fraction as F
        for k in range(0, n + 1):
            p = F(math.comb(n, k), 2 ** n)
            add("r-quant", f"{n} fair coins are tossed. Probability of exactly {k} head{'s' if k != 1 else ''}:", str(p), [str(F(1, 2 ** n)) if p != F(1, 2 ** n) else str(F(1, 2)), str(F(k + 1, 2 ** n)), str(F(k, n)) if F(k, n) != p else "3/4", str(F(math.comb(n, k), 2 ** (n + 1)))], f"C({n},{k}) / 2^{n} = {math.comb(n, k)}/{2 ** n} = {p}.")
    for _ in range(10):
        b, a = R.choice([100, 200, 250, 400, 500, 800]), R.choice([10, 15, 20, 25, 30, 40, 50])
        new = b * (1 + a / 100)
        add("r-quant", f"A value rises from {b} to {new:g}. The percentage increase is:", f"{a}%", [f"{a + 5}%", f"{(new - b) / new * 100:.1f}%", f"{a * 2}%", f"{a - 5}%"], f"({new:g} − {b})/{b} × 100 = {a}%.")

# ---------------- Networks ----------------
def ip_tools():
    def ip2i(s): return sum(int(x) << (24 - 8 * i) for i, x in enumerate(s.split(".")))
    def i2ip(n): return ".".join(str((n >> (24 - 8 * i)) & 255) for i in range(4))
    for _ in range(26):
        pre = R.choice([24, 25, 26, 27, 28, 29, 30, 20, 22, 23])
        ip = f"{R.choice([10, 172, 192])}.{R.randint(0, 255)}.{R.randint(0, 255)}.{R.randint(1, 254)}"
        n = ip2i(ip); mask = (0xffffffff << (32 - pre)) & 0xffffffff
        net, bc = n & mask, (n & mask) | (~mask & 0xffffffff)
        hosts = 2 ** (32 - pre) - 2
        kind = R.choice(["net", "bc", "hosts", "mask"])
        if kind == "net":
            add("n-network", f"What is the network address of {ip}/{pre}?", i2ip(net), [i2ip(bc), i2ip(net + 1), i2ip(n), i2ip((net - (1 << (32 - pre))) & 0xffffffff)], f"Mask /{pre} = {i2ip(mask)}; IP AND mask = {i2ip(net)}.")
        elif kind == "bc":
            add("n-network", f"What is the broadcast address of the subnet containing {ip}/{pre}?", i2ip(bc), [i2ip(net), i2ip(bc - 1), i2ip(bc + 1 if bc < 0xffffffff else bc - 2), i2ip(n)], f"Network {i2ip(net)}; block size {2 ** (32 - pre)}; broadcast = {i2ip(bc)}.")
        elif kind == "hosts":
            add("n-network", f"How many usable host addresses are there in a /{pre} network?", f"{hosts:,}", [f"{hosts + 2:,}", f"{hosts // 2:,}", f"{(hosts + 2) * 2 - 2:,}", f"{hosts + 1:,}"], f"2^(32 − {pre}) − 2 = {hosts:,}.")
        else:
            add("n-network", f"The subnet mask for prefix /{pre} in dotted decimal is:", i2ip(mask), [i2ip((mask << 1) & 0xffffffff), i2ip((mask >> 1) | 0x80000000), i2ip((mask << 2) & 0xffffffff)], f"{pre} ones followed by {32 - pre} zeros = {i2ip(mask)}.")
    for _ in range(12):
        f = R.randint(1, 239)
        c = "A" if f <= 126 else "B" if 128 <= f <= 191 else "C" if 192 <= f <= 223 else "D" if f >= 224 else None
        if not c:
            continue
        ip = f"{f}.{R.randint(0, 255)}.{R.randint(0, 255)}.{R.randint(1, 254)}"
        add("n-network", f"The IPv4 address {ip} belongs to class:", "Class "+c, ["Class "+x for x in "ABCDE" if x != c], "First octet ranges: A 1–126, B 128–191, C 192–223, D 224–239, E 240–255.")
    for _ in range(8):
        base = R.choice([24, 16]); need = R.choice([2, 4, 6, 8, 12, 16, 30, 50])
        bits = math.ceil(math.log2(need)); pre = base + bits
        add("n-network", f"A /{base} network must be split into at least {need} equal subnets. What prefix should each subnet use?", f"/{pre}", [f"/{pre - 1}", f"/{pre + 1}", f"/{base + need if base + need <= 32 else pre + 2}"], f"Need 2ⁿ ≥ {need} → n = {bits} borrowed bits → /{base} + {bits} = /{pre}.")

def crc(d, g):
    n = len(g) - 1; a = list(d + "0" * n)
    for i in range(len(d)):
        if a[i] == "1":
            for j in range(len(g)):
                a[i + j] = str(int(a[i + j]) ^ int(g[j]))
    return "".join(a[-n:])

def datalink():
    for _ in range(18):
        g = R.choice(["1011", "1101", "1001", "10011", "111"])
        d = "1" + "".join(R.choice("01") for _ in range(R.randint(4, 7)))
        r = crc(d, g)
        alts = set()
        while len(alts) < 3:
            x = "".join(R.choice("01") for _ in range(len(r)))
            if x != r:
                alts.add(x)
        add("n-datalink", f"Data {d} is sent using CRC with generator {g}. What is the CRC (remainder) appended?", r, sorted(alts), f"Append {len(g)-1} zeros: {d}{'0'*(len(g)-1)}; mod-2 divide by {g}; remainder = {r}. Codeword = {d}{r}.")
    for m in [4, 5, 6, 7, 8, 10, 11, 16, 26, 32]:
        r = 1
        while 2 ** r < m + r + 1:
            r += 1
        add("n-datalink", f"How many Hamming (parity) bits are needed to correct a single-bit error in {m} data bits?", r, [r - 1, r + 1, r + 2], f"Smallest r with 2^r ≥ m + r + 1: 2^{r} = {2**r} ≥ {m + r + 1}.")
    for d in [2, 3, 4, 5, 6, 7, 9]:
        add("n-datalink", f"A code has minimum Hamming distance {d}. How many bit errors can it detect?", d - 1, [d, d + 1, (d - 1) // 2 if (d - 1) // 2 != d - 1 else d - 2], f"Detect up to d − 1 = {d - 1}.")
        add("n-datalink", f"A code has minimum Hamming distance {d}. How many bit errors can it correct?", (d - 1) // 2, [d - 1 if d - 1 != (d - 1) // 2 else d, d // 2 + 1, d], f"Correct up to ⌊(d − 1)/2⌋ = {(d - 1)//2}.")
    for m in [2, 3, 4, 5, 6, 7]:
        add("n-datalink", f"With {m}-bit sequence numbers, the maximum sender window in Go-Back-N is:", 2 ** m - 1, [2 ** m, 2 ** (m - 1), 2 ** m + 1], f"2^m − 1 = {2**m - 1}.")
        add("n-datalink", f"With {m}-bit sequence numbers, the maximum window size in Selective Repeat is:", 2 ** (m - 1), [2 ** m, 2 ** m - 1, 2 ** (m - 1) - 1], f"2^(m−1) = {2**(m-1)}.")
    for a in [0.5, 1, 1.5, 2, 2.5, 4.5, 0.25]:
        e = 1 / (1 + 2 * a)
        add("n-datalink", f"In stop-and-wait, propagation delay / transmission delay a = {a:g}. Link efficiency is:", f"{e*100:.1f}%".replace(".0%", "%"), [f"{100/(1+a):.1f}%".replace(".0%", "%"), f"{min(100, 2*e*100):.1f}%".replace(".0%", "%"), f"{e*50:.1f}%".replace(".0%", "%")], f"η = 1/(1 + 2a) = 1/(1 + {2*a:g}) = {e*100:.1f}%.")
    for N, a in [(3, 2), (5, 2), (7, 3), (4, 1), (2, 4)]:
        e = min(1, N / (1 + 2 * a))
        add("n-datalink", f"A sliding-window protocol uses window N = {N} with a = {a}. Its efficiency is:", f"{e*100:.1f}%".replace(".0%", "%"), [f"{100/(1+2*a):.1f}%".replace(".0%", "%"), f"{min(100, N/(1+a)*100):.1f}%".replace(".0%", "%"), f"{e*50:.1f}%".replace(".0%", "%")], f"η = min(1, N/(1 + 2a)) = min(1, {N}/{1+2*a}) = {e*100:.1f}%.")

def physical():
    for B, snr in [(3000, 3), (3000, 7), (4000, 15), (1000, 1), (2000, 31), (5000, 63), (1000, 255), (4000, 7)]:
        c = B * math.log2(1 + snr)
        add("n-physical", f"A channel has bandwidth {B} Hz and SNR = {snr}. Shannon capacity is:", f"{c:,.0f} bps", [f"{B*snr:,} bps", f"{2*B*math.log2(1+snr):,.0f} bps", f"{B*math.log2(snr) if snr>1 else B*2:,.0f} bps"], f"C = B log₂(1 + SNR) = {B} × log₂{1+snr} = {c:,.0f} bps.")
    for B, L in [(3000, 2), (3000, 4), (4000, 8), (2000, 16), (1000, 4), (5000, 2), (6000, 8)]:
        c = 2 * B * math.log2(L)
        add("n-physical", f"Maximum bit rate (Nyquist) of a noiseless {B} Hz channel with {L} signal levels:", f"{c:,.0f} bps", [f"{B*math.log2(L):,.0f} bps", f"{2*B*L:,} bps", f"{4*B*math.log2(L):,.0f} bps"], f"C = 2B log₂L = 2×{B}×{math.log2(L):g} = {c:,.0f} bps.")
    for s in [10, 100, 1000, 10000, 100000, 1000000]:
        db = 10 * math.log10(s)
        add("n-physical", f"An SNR (power ratio) of {s:,} expressed in decibels is:", f"{db:g} dB", [f"{db*2:g} dB", f"{db/2:g} dB", f"{db+10:g} dB"], f"10 log₁₀({s}) = {db:g} dB.")
    for bits, rate, lab in [(1000, 1e6, "1 Mbps"), (12000, 1e6, "1 Mbps"), (8000, 1e5, "100 kbps"), (1500 * 8, 1e7, "10 Mbps"), (64 * 8, 1e7, "10 Mbps"), (1e6, 1e8, "100 Mbps")]:
        t = bits / rate * 1000
        add("n-physical", f"Transmission delay of a {int(bits):,}-bit frame on a {lab} link:", f"{t:g} ms", [f"{t*10:g} ms", f"{t/10:g} ms", f"{t*8:g} ms"], f"Delay = L/R = {int(bits):,}/{int(rate):,} s = {t:g} ms.")
    for d, v in [(2000, 2e8), (4000, 2e8), (10000, 2e8), (200, 2e8), (36000e3, 3e8)]:
        t = d / v * 1000
        add("n-physical", f"Propagation delay over {d/1000:g} km at {v/1e8:g}×10⁸ m/s is:", f"{t:g} ms", [f"{t*10:g} ms", f"{t/10:g} ms", f"{t*2:g} ms"], f"d/v = {d:g}/{v:g} s = {t:g} ms.")

def mac():
    for rate, d, v in [(10e6, 2000, 2e8), (100e6, 200, 2e8), (1e9, 200, 2e8), (10e6, 5000, 2e8), (10e6, 1000, 2e8)]:
        bits = 2 * d / v * rate
        add("n-mac", f"CSMA/CD: data rate {rate/1e6:g} Mbps, cable {d:g} m, signal speed {v/1e8:g}×10⁸ m/s. Minimum frame size (bits) for collision detection:", f"{bits:g}", [f"{bits/2:g}", f"{bits*2:g}", f"{bits+64:g}"], f"L ≥ 2 × Tp × R = 2 × {d}/{v:g} × {rate:g} = {bits:g} bits.")

# ---------------- DBMS ----------------
def closure(X, F):
    X = set(X); ch = True
    while ch:
        ch = False
        for l, r in F:
            if set(l) <= X and not set(r) <= X:
                X |= set(r); ch = True
    return X

def cand_keys(attrs, F):
    ks = []
    for k in range(1, len(attrs) + 1):
        for c in itertools.combinations(attrs, k):
            if closure(c, F) == set(attrs) and not any(set(x) <= set(c) for x in ks):
                ks.append(c)
    return ["".join(k) for k in ks]

def dbms():
    for n in range(3, 8):
        add("d-relational", f"A relation has {n} attributes and its only candidate key is a single attribute A. How many super keys does it have?", 2 ** (n - 1), [2 ** n, 2 ** n - 1, 2 ** (n - 1) - 1], f"A plus any subset of the other {n-1} attributes: 2^{n-1} = {2**(n-1)}.")
    for _ in range(8):
        r, s, dr, ds = R.randint(3, 30), R.randint(2, 20), R.randint(2, 6), R.randint(2, 6)
        add("d-relational", f"R has {r} tuples and {dr} attributes; S has {s} tuples and {ds} attributes. R × S has:", f"{r*s} tuples, {dr+ds} attributes", [f"{r+s} tuples, {dr+ds} attributes", f"{r*s} tuples, {dr*ds} attributes", f"{r+s} tuples, {dr*ds} attributes"], f"Cartesian product: tuples multiply ({r}×{s}), attributes add ({dr}+{ds}).")
    attrs = "ABCDE"
    made = 0
    while made < 30:
        k = R.randint(3, 5)
        F = []
        for _ in range(k):
            l = "".join(sorted(R.sample(attrs, R.choice([1, 1, 2]))))
            r = R.choice([x for x in attrs if x not in l])
            F.append((l, r))
        ks = cand_keys(attrs, F)
        if not ks or len(ks[0]) > 3:
            continue
        fds = ", ".join(f"{l}→{r}" for l, r in F)
        key = ks[0]
        wrong = []
        for c in itertools.chain(itertools.combinations(attrs, len(key)), itertools.combinations(attrs, len(key) + 1)):
            c = "".join(c)
            if c not in ks and not any(set(x) <= set(c) for x in ks):
                wrong.append(c)
        if len(wrong) < 3:
            continue
        R.shuffle(wrong)
        add("d-norm", f"R(A, B, C, D, E) with FDs {{{fds}}}. Which of these is a candidate key?", key, wrong, f"{key}⁺ = ABCDE and no proper subset of {key} determines all attributes. Candidate key(s): {', '.join(ks)}.")
        X = R.choice([x for x in attrs if len(closure(x, F)) > 1] or ["A"])
        cl = "".join(sorted(closure(X, F)))
        dis = set()
        for _ in range(20):
            y = "".join(sorted(set(cl) ^ set(R.sample(attrs, 1))))
            if y and y != cl:
                dis.add(y)
        add("d-norm", f"R(A, B, C, D, E) with FDs {{{fds}}}. The closure {X}⁺ is:", "{" + cl + "}", ["{" + d + "}" for d in sorted(dis)[:3]], f"Start with {X} and repeatedly apply FDs whose left side is contained: {X}⁺ = {{{cl}}}.")
        made += 1
    for B, Rr, r in [(1024, 100, 10000), (2048, 128, 30000), (4096, 200, 50000), (512, 64, 2000), (1024, 256, 8192), (4096, 512, 100000)]:
        bfr = B // Rr; blocks = math.ceil(r / bfr)
        add("d-storage", f"Block size {B} bytes, fixed record size {Rr} bytes (unspanned), {r:,} records. Number of blocks needed:", f"{blocks:,}", [f"{math.ceil(r*Rr/B):,}" if math.ceil(r*Rr/B) != blocks else f"{blocks+10:,}", f"{r//bfr - 1:,}", f"{blocks*2:,}"], f"bfr = ⌊{B}/{Rr}⌋ = {bfr}; blocks = ⌈{r}/{bfr}⌉ = {blocks}.")
        add("d-storage", f"Block size {B} bytes and record size {Rr} bytes (unspanned). Blocking factor:", bfr, [bfr + 1, B / Rr if B / Rr != bfr else bfr - 1, bfr * 2], f"⌊{B}/{Rr}⌋ = {bfr}.")
    for b in [100, 500, 1000, 1024, 3000, 4096, 10000, 65536]:
        k = math.ceil(math.log2(b))
        add("d-storage", f"A sorted file occupies {b:,} blocks. Worst-case block accesses for binary search:", k, [k + 1, k - 1, b // 2], f"⌈log₂ {b}⌉ = {k}.")
    for p in [3, 4, 5, 6, 7, 10, 50, 100]:
        add("d-storage", f"In a B+ tree of order p = {p} (max pointers per internal node), the minimum number of pointers in a non-root internal node is:", math.ceil(p / 2), [p, p - 1, max(2, math.ceil(p / 2) - 1) if math.ceil(p/2)-1 != 1 else 2 if math.ceil(p/2)!=2 else 3], f"⌈p/2⌉ = ⌈{p}/2⌉ = {math.ceil(p/2)}.")

def txn():
    ops = ["R", "W"]
    made = 0
    while made < 22:
        T = [1, 2, 3] if R.random() < .5 else [1, 2]
        items = ["X", "Y"]
        sched = [(R.choice(T), R.choice(ops), R.choice(items)) for _ in range(R.randint(4, 6))]
        if len({t for t, _, _ in sched}) < 2:
            continue
        edges = set()
        for i, (ti, oi, xi) in enumerate(sched):
            for tj, oj, xj in sched[i + 1:]:
                if ti != tj and xi == xj and "W" in (oi, oj):
                    edges.add((ti, tj))
        # cycle check
        nodes = sorted({t for t, _, _ in sched})
        def cyc():
            g = {n: [b for a, b in edges if a == n] for n in nodes}; st = {}
            def dfs(u):
                st[u] = 1
                for v in g[u]:
                    if st.get(v) == 1 or (v not in st and dfs(v)):
                        return True
                st[u] = 2; return False
            return any(n not in st and dfs(n) for n in nodes)
        c = cyc()
        s = ", ".join(f"{o}{t}({x})" for t, o, x in sched)
        e = ", ".join(f"T{a}→T{b}" for a, b in sorted(edges)) or "none"
        add("d-txn", f"Is the schedule {s} conflict serializable?", "No — precedence graph has a cycle" if c else "Yes — precedence graph is acyclic", ["Yes — precedence graph is acyclic" if c else "No — precedence graph has a cycle", "Only view serializable", "Cannot be determined without commit points"], f"Conflicting pairs (same item, different transactions, at least one write) give edges: {e}. {'A cycle exists, so not conflict serializable.' if c else 'No cycle, so it is conflict serializable.'}")
        made += 1

# ---------------- SAD / SE ----------------
def sad():
    for _ in range(14):
        N = R.randint(5, 16); E = N + R.randint(0, 6); P = 1
        v = E - N + 2 * P
        add("s-se", f"A control-flow graph has {E} edges and {N} nodes (one connected component). Its cyclomatic complexity is:", v, [E - N, E + N, v + 1, E - N + 1 if E - N + 1 != v else v + 2], f"V(G) = E − N + 2P = {E} − {N} + 2 = {v}.")
    for d in range(1, 9):
        add("s-se", f"A program (single entry, single exit) has {d} binary decision points. Its cyclomatic complexity is:", d + 1, [d, d + 2, 2 ** d if 2 ** d not in (d, d + 1, d + 2) else 2 * d + 3], f"V(G) = decisions + 1 = {d + 1}.")
    for k in [10, 20, 32, 50, 100]:
        e = 2.4 * k ** 1.05
        add("s-se", f"Using basic COCOMO (organic: a = 2.4, b = 1.05), estimated effort for {k} KLOC is about:", f"{e:.1f} person-months", [f"{3.0*k**1.12:.1f} person-months", f"{3.6*k**1.2:.1f} person-months", f"{2.4*k:.1f} person-months"], f"E = 2.4 × {k}^1.05 ≈ {e:.1f} PM.")
    for ufp, s in [(100, 35), (200, 42), (150, 20), (300, 50), (250, 70), (120, 0)]:
        fp = ufp * (0.65 + 0.01 * s)
        add("s-se", f"Unadjusted function points = {ufp}; sum of the 14 complexity factors ΣFi = {s}. Adjusted FP =", f"{fp:g}", [f"{ufp*(1+0.01*s):g}", f"{ufp*0.65:g}" if fp != ufp*0.65 else f"{fp+10:g}", f"{ufp+s:g}"], f"FP = UFP × (0.65 + 0.01 × ΣFi) = {ufp} × {0.65 + 0.01*s:.2f} = {fp:g}.")
    for _ in range(12):
        inv = R.choice([200000, 300000, 500000, 600000, 800000, 1000000, 1200000]); save_ = R.choice([50000, 100000, 125000, 150000, 200000, 250000])
        pb = inv / save_
        if pb != int(pb) and pb * 2 != int(pb * 2):
            continue
        add("s-feasibility", f"A system costs ₹ {inv:,} and saves ₹ {save_:,} per year. Payback period:", f"{pb:g} years", [f"{pb + 1:g} years", f"{pb / 2:g} years", f"{save_ / inv * 100:g} years" if save_ / inv * 100 != pb else f"{pb+2:g} years"], f"Payback = investment / annual saving = {inv:,}/{save_:,} = {pb:g} years.")
    for F_, i, n in [(1210, 10, 2), (1331, 10, 3), (1100, 10, 1), (11236, 6, 2), (2420, 10, 2), (14641, 10, 4)]:
        pv = F_ / (1 + i / 100) ** n
        add("s-feasibility", f"Present value of ₹ {F_:,} received after {n} year{'s' if n > 1 else ''} at {i}% discount rate:", f"₹ {pv:,.0f}", [f"₹ {F_*(1+i/100)**n:,.0f}", f"₹ {F_ - F_*i*n/100:,.0f}", f"₹ {pv+100:,.0f}"], f"PV = F/(1 + i)ⁿ = {F_}/{1+i/100:g}^{n} = {pv:,.0f}.")
    for n in range(2, 8):
        add("s-tools", f"A limited-entry decision table has {n} independent yes/no conditions. Number of rules (columns) in the complete table:", 2 ** n, [n * 2, n ** 2 if n ** 2 != 2 ** n else n + 10, 2 ** n - 1], f"2^{n} = {2**n}.")

# ---------------- Java output prediction ----------------
def jdiv(a, b):
    q = abs(a) // abs(b); return q if (a >= 0) == (b > 0) else -q
def jmod(a, b): return a - jdiv(a, b) * b

def java():
    for _ in range(14):
        a, b = R.randint(-30, 40), R.choice([2, 3, 4, 5, 6, 7, -3, -4])
        if a == 0:
            continue
        add("p-java", f"What does this print?  System.out.println({a} / {b} + \" \" + {a} % {b});", f"{jdiv(a, b)} {jmod(a, b)}", [f"{a // b} {a % b}" if f"{a//b} {a%b}" != f"{jdiv(a,b)} {jmod(a,b)}" else f"{jdiv(a,b)+1} {jmod(a,b)}", f"{a / b:.1f} {jmod(a, b)}", f"{jdiv(a, b)} {abs(jmod(a, b)) + 1}"], f"Integer division truncates toward zero ({jdiv(a,b)}); % takes the sign of the dividend ({jmod(a,b)}).")
    for _ in range(10):
        a, b = R.randint(1, 20), R.randint(1, 20)
        add("p-java", f"Output of: System.out.println({a} + {b} + \"RPSC\" + {a} + {b});", f"{a+b}RPSC{a}{b}", [f"{a}{b}RPSC{a+b}", f"{a+b}RPSC{a+b}", f"{a}{b}RPSC{a}{b}"], "Evaluated left to right: numbers add until a String appears, then everything is concatenated.")
    for _ in range(10):
        x = R.randint(1, 20)
        y = x + (x + 2)  # x++ + ++x
        add("p-java", f"int x = {x}; int y = x++ + ++x; What are x and y?", f"x = {x+2}, y = {y}", [f"x = {x+1}, y = {2*x+1}", f"x = {x+2}, y = {2*x+2}", f"x = {x+2}, y = {2*x+4}"], f"x++ yields {x} (x becomes {x+1}); ++x makes x {x+2} and yields {x+2}; y = {x} + {x+2} = {y}.")
    for _ in range(8):
        x = R.randint(2, 15)
        add("p-java", f"int a = {x}; int b = a-- - --a; What is b?", 2, [0, 1, -2], f"a-- yields {x} (a → {x-1}); --a makes a {x-2}; b = {x} − {x-2} = 2.")
    for v, s in [(8, 1), (16, 2), (40, 3), (-8, 1), (-16, 2), (5, 1), (100, 2), (-1, 4)]:
        r = (v >> s) if v >= 0 else -((-v - 1) >> s) - 1
        add("p-java", f"Value of {v} >> {s} in Java (int)?", r, [v << s, r + 1, (v & 0xffffffff) >> s if v < 0 else r - 1], f"Arithmetic right shift keeps the sign: {v} >> {s} = {r}.")
    for v, s in [(-8, 28), (-1, 28), (-16, 30), (-1, 31)]:
        r = (v & 0xffffffff) >> s
        add("p-java", f"Value of {v} >>> {s} in Java (int)?", r, [v >> s if (v >> s) != r else r + 1, -r, r * 2], f">>> fills with zeros: (unsigned 32-bit {v & 0xffffffff}) >> {s} = {r}.")
    words = ["PROGRAMMER", "RAJASTHAN", "DATABASE", "NETWORK", "SERVLET", "COMPILER", "ENCAPSULATION"]
    for w in words:
        b = R.randint(1, len(w) - 4); e = R.randint(b + 2, len(w))
        add("p-java", f"\"{w}\".substring({b}, {e}) returns:", w[b:e], [w[b:e + 1] if e < len(w) else w[b - 1:e], w[b + 1:e + 1] if e < len(w) else w[b-1:e-1], w[b - 1:e - 1]], f"Characters at index {b} to {e-1}: \"{w[b:e]}\" (end index excluded).")
        c = R.choice(sorted(set(w)))
        add("p-java", f"\"{w}\".indexOf('{c}') returns:", w.index(c), [w.index(c) + 1, w.rindex(c) if w.rindex(c) != w.index(c) else len(w), -1], f"First occurrence of '{c}' is at index {w.index(c)} (0-based).")
        add("p-java", f"\"{w}\".length() returns:", len(w), [len(w) - 1, len(w) + 1, len(w) * 2], f"{len(w)} characters.")
    for a, b in [(5, 3), (12, 10), (6, 3), (9, 4), (15, 7)]:
        add("p-java", f"What is {a} & {b} in Java?", a & b, [a | b, a ^ b if (a ^ b) not in (a & b, a | b) else a + b, a + b], f"Bitwise AND: {a:04b} & {b:04b} = {a & b:04b} = {a & b}.")
        add("p-java", f"What is {a} ^ {b} in Java?", a ^ b, [a | b if (a | b) != (a ^ b) else a + b + 1, a & b, a ** b if a ** b < 10**6 else a * b], f"XOR: {a:04b} ^ {b:04b} = {a ^ b:04b} = {a ^ b} (in Java ^ is XOR, not power).")
    for a, b in [(10, 20), (7, 3), (-5, 5), (15, 15)]:
        add("p-java", f"int a = {a}, b = {b}; System.out.println(a > b ? a : b);", max(a, b) if a != b else b, [min(a, b) - 1 if a == b else min(a, b), a + b, "Compile error"], f"Ternary returns a if a > b, else b → {max(a,b)}.")

def di():
    from fractions import Fraction as Fr
    cos=["A","B","C","D"]; yrs=[2021,2022,2023,2024]
    for k in range(6):
        tab={c:[R.choice(range(100,500,20)) for _ in yrs] for c in cos}
        t="\n".join(f"Company {c}: "+", ".join(f"{y} = {v}" for y,v in zip(yrs,tab[c])) for c in cos)
        head=f"Sales (₹ lakh):\n{t}\n"
        c=R.choice(cos); y=R.randint(1,3); a,b=tab[c][y-1],tab[c][y]
        g=(b-a)/a*100
        add("r-ds", head+f"Percentage change in Company {c}’s sales from {yrs[y-1]} to {yrs[y]}?", f"{g:+.1f}%", [f"{-g:+.1f}%" if abs(g)>0.05 else "+5.0%", f"{(b-a)/b*100:+.1f}%" if abs((b-a)/b*100-g)>0.05 else f"{g+3:+.1f}%", f"{g+10:+.1f}%"], f"({b} − {a}) / {a} × 100 = {g:+.1f}%.")
        c=R.choice(cos); av=sum(tab[c])/4
        add("r-ds", head+f"Average annual sales of Company {c} over the four years?", f"{av:g}", [f"{av+15:g}", f"{av-10:g}", f"{sum(tab[c])/3:.1f}"], f"({' + '.join(map(str,tab[c]))}) / 4 = {av:g}.")
        y=R.randint(0,3); c1,c2=R.sample(cos,2); r=Fr(tab[c1][y],tab[c2][y])
        add("r-ds", head+f"Ratio of Company {c1}’s to Company {c2}’s sales in {yrs[y]}?", f"{r.numerator}:{r.denominator}", [f"{r.denominator}:{r.numerator}" if r!=1 else "2:1", f"{r.numerator+1}:{r.denominator}", f"{r.numerator}:{r.denominator+1}"], f"{tab[c1][y]} : {tab[c2][y]} = {r.numerator}:{r.denominator}.")
        y=R.randint(0,3); best=max(cos,key=lambda c:tab[c][y])
        if sum(1 for c in cos if tab[c][y]==tab[best][y])==1:
            add("r-ds", head+f"Which company had the highest sales in {yrs[y]}?", f"Company {best}", [f"Company {c}" for c in cos if c!=best], f"{yrs[y]}: "+", ".join(f"{c} {tab[c][y]}" for c in cos)+".")
    for tot,items in [(72000,[("Rent",90),("Food",120),("Education",72),("Savings",78)]),(54000,[("Salaries",150),("Hardware",60),("Software",80),("Training",70)]),(36000,[("Fuel",45),("Food",135),("Travel",100),("Others",80)])]:
        for name,ang in items:
            v=tot*ang//360
            add("r-ds", f"In a pie chart of a total budget of ₹ {tot:,}, ‘{name}’ has a {ang}° sector. Amount spent on {name}:", f"₹ {v:,}", [f"₹ {v+tot//36:,}", f"₹ {tot*ang//100:,}" if tot*ang//100!=v else f"₹ {v*2:,}", f"₹ {max(v-tot//72,100):,}"], f"{ang}/360 × {tot:,} = {v:,}.")

for fn in [series, coding, direction, quant, ip_tools, datalink, physical, mac, dbms, txn, sad, java, di]:
    fn()
