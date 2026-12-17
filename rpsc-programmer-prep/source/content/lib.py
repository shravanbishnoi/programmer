SUBJECTS = []
TOPICS = []
MCQS = []
FULLFORMS = []

def subject(sid, name, paper, blurb):
    SUBJECTS.append({"id": sid, "name": name, "paper": paper, "blurb": blurb})

def topic(sid, tid, title, md):
    TOPICS.append({"subject": sid, "id": tid, "title": title, "md": md.strip("\n")})

def mcqs(tid, items, level="pyq"):
    for it in items:
        q, opts, ans, exp = it[:4]
        o = list(opts) if isinstance(opts, list) else [x.strip() for x in opts.split(" | ")]
        assert len(o) == 4, (tid, q, o)
        assert 0 <= ans < 4, (tid, q)
        MCQS.append({"t": tid, "q": q, "o": o, "a": ans, "e": exp,
                     "l": it[4] if len(it) > 4 else level})

def ff(subj, rows):
    for line in rows.strip().splitlines():
        a, b = line.split("=", 1)
        FULLFORMS.append({"s": subj, "a": a.strip(), "f": b.strip()})

SYLLABUS = []
def syl(paper, subject, item, topics):
    SYLLABUS.append({"p": paper, "s": subject, "i": item, "t": topics})

EXTRAS = {}
def X(tid, defs, ex, qs):
    d = [l.split(" | ", 1) for l in defs.strip().splitlines() if l.strip()]
    q = [l.split(" | ", 2) for l in qs.strip().splitlines() if l.strip()]
    for x in d: assert len(x) == 2, (tid, x)
    for x in q: assert len(x) == 3, (tid, x)
    EXTRAS[tid] = {"defs": [[a.strip(), b.strip()] for a, b in d], "ex": ex.strip("\n"), "qs": [[a.strip(), b.strip(), c.strip()] for a, b, c in q]}
