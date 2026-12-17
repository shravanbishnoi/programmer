from lib import *

subject("reason", "Reasoning & Numerical Analysis", 1,
        "Logical, analytical and numerical ability — fast marks if you know the tricks.")

topic("reason", "r-series", "Number & letter series", r"""
## What they test
A sequence follows a hidden rule. Your job: find the rule in under 30 seconds.

## The 6-check routine (try in this order)
1. **Differences** — subtract neighbours. Constant? Then arithmetic. Differences themselves in a series? Go one level deeper.
2. **Ratios** — divide neighbours (×2, ×3, ×1.5 …).
3. **Squares / cubes** — 1, 4, 9, 16 … or n² ± 1, n³ ± n.
4. **Primes** — 2, 3, 5, 7, 11, 13, 17, 19, 23, 29 …
5. **Mixed operations** — ×2+1, ×3−1, ×1+1, ×2+2, ×3+3 …
6. **Alternate series** — two series interleaved (odd positions / even positions).

```steps
Series: 2, 6, 12, 20, 30, ?
Step 1 — differences: 4, 6, 8, 10
Step 2 — differences rise by 2, so next difference = 12
Step 3 — answer: 30 + 12 = 42
Shortcut: terms are n(n+1): 1·2, 2·3, 3·4, 4·5, 5·6, 6·7 = 42
```

## Letter series trick
Memorise positions: **EJOTY** → E=5, J=10, O=15, T=20, Y=25. Reverse position = 27 − position (A↔Z, B↔Y …).

| Letter | Pos | Letter | Pos |
|---|---|---|---|
| E | 5 | T | 20 |
| J | 10 | Y | 25 |
| O | 15 | M | 13 (middle) |

> **Trap:** In “wrong term” questions, check every term against your rule — the odd one may sit early in the series.
""")

topic("reason", "r-coding", "Coding–decoding", r"""
## Types
- **Letter shift**: each letter moved +n / −n (CAT → DBU is +1).
- **Reverse / opposite**: A↔Z, B↔Y (sum of positions = 27).
- **Positional value**: word coded as sum/product of letter positions.
- **Substitution**: “sky is called sea, sea is called water…” — answer is the *new name*.
- **Sentence coding**: compare two sentences, the common word ↔ common code.

```steps
If MANGO is coded as NBOHP, how is APPLE coded?
M→N, A→B, N→O, G→H, O→P : every letter +1
A→B, P→Q, P→Q, L→M, E→F
Answer: BQQMF
```

> **Trick:** Write the alphabet with numbers once on your rough sheet at the start of the paper — it pays off across 5–8 questions.
""")

topic("reason", "r-blood", "Blood relations", r"""
## Method: draw a family tree
- **+** male, **−** female, `=` married couple, vertical line = generation.
- Start from the person who is *named last* in “pointing” questions (“…is the only son of my mother’s father”).

```mermaid
flowchart TD
  GF["Grandfather (+)"] --- GM["Grandmother (−)"]
  GF --> F["Father (+)"]
  GF --> A["Aunt (−)"]
  F --- M["Mother (−)"]
  F --> Me["Me"]
  F --> S["Sister (−)"]
```

## Must-know words
| Word | Meaning |
|---|---|
| Paternal | father’s side |
| Maternal | mother’s side |
| Sibling | brother or sister |
| Spouse | husband or wife |
| Nephew / Niece | son / daughter of sibling |
| Only son of grandfather | = father (or uncle if “only” missing) |

> **Trap:** Gender of the speaker is often *not* given — don’t assume.
""")

topic("reason", "r-direction", "Direction sense & distance", r"""
## Rules
- Right turn = clockwise 90°, left turn = anticlockwise 90°.
- Facing North: right is East, left is West.
- Shortest distance = **Pythagoras**: √(x² + y²).
- At sunrise, shadow falls **West**; at sunset, shadow falls **East**. At noon there is (almost) no shadow.

```steps
Ram walks 3 km North, turns right and walks 4 km. How far from start?
After 3 km North → (0, 3)
Turn right (now facing East), 4 km → (4, 3)
Distance = √(4² + 3²) = √25 = 5 km, direction North-East
```

> **Trick:** Draw a small + with N at top before starting. Track only net East–West and net North–South.
""")

topic("reason", "r-syllogism", "Syllogism & statements", r"""
## Venn method (fastest & safest)
Draw the *minimum* overlap that satisfies every statement. A conclusion follows only if it is true in **every** possible diagram.

| Statement | Meaning |
|---|---|
| All A are B | A circle inside B |
| Some A are B | A and B overlap |
| No A is B | separate circles |
| Some A are not B | part of A outside B |

## Complementary pair (either–or)
If neither “Some A are B” nor “No A is B” follows definitely, but the two are about the same pair, then **“Either I or II follows.”**

## Quick rules
- All + All = All
- All + No = No
- Some + All = Some
- Some + No = Some not (reversed)
- Two particular (Some + Some) → **no definite conclusion**

> **Trap:** “Some A are B” does **not** mean “Some A are not B”.
""")

topic("reason", "r-arrange", "Seating arrangement & puzzles", r"""
## Linear
- Facing North: left = West end. Facing South: left and right flip.
- Fix the **definite** clue first (“A sits at the extreme end”), then the relative ones.

## Circular
- Facing centre: **left = clockwise**, right = anticlockwise.
- Facing outward: left = anticlockwise.
- n people in a circle → (n−1)! arrangements.

## Puzzle grid
Make a table (person × attribute). Mark ✔ and ✘. Use elimination; each row and column must have exactly one ✔.

> **Trick:** If two arrangements both look possible, check the *question* — often both give the same answer.
""")

topic("reason", "r-ds", "Data sufficiency & data interpretation", r"""
## Data sufficiency — the standard answer key
1. Statement I alone is sufficient
2. Statement II alone is sufficient
3. Either alone is sufficient
4. Both together are needed
5. Even both are not sufficient

**Never actually solve fully** — you only need to know *if* it can be solved.

## Data interpretation
Tables, bar graphs, pie charts, line graphs.
- Pie chart: sector angle = (value / total) × 360°.
- % change = (new − old) / old × 100.
- Approximate! Options are usually far apart.

```steps
Pie chart: Total budget ₹ 72,000. Sector for Rent = 90°.
Rent share = 90 / 360 = 1/4
Rent = 72,000 / 4 = ₹ 18,000
```
""")

topic("reason", "r-quant", "Numerical ability (arithmetic)", r"""
## Formula sheet
| Topic | Formula |
|---|---|
| Percentage change | (New − Old) / Old × 100 |
| Successive % change a, b | a + b + ab/100 |
| Profit % | (SP − CP) / CP × 100 |
| Simple interest | SI = P·R·T / 100 |
| Compound interest | A = P(1 + R/100)ⁿ |
| CI − SI (2 years) | P(R/100)² |
| Average speed (equal distances) | 2xy / (x + y) |
| Time & work | A in a days, B in b days → together ab/(a+b) |
| Relative speed (opposite) | u + v |
| Train crossing a pole | length / speed |
| Clock angle | |30H − 5.5M| |
| Probability | favourable / total |

## Speed conversions
km/h → m/s: × 5/18. m/s → km/h: × 18/5.

## Calendar
- Odd days: normal year = 1, leap year = 2.
- Leap year: divisible by 4; century years only if divisible by 400 (1900 ✘, 2000 ✔).

```steps
At 3:40, angle between hands?
Formula |30H − 5.5M| = |30×3 − 5.5×40|
= |90 − 220| = 130°
Answer: 130°
```

> **Trick:** In 12 hours the hands coincide **11 times**, and are at right angle **22 times**.
""")

mcqs("r-series", [
 ("Find the next term: 3, 7, 15, 31, 63, ?", "127 | 125 | 126 | 129", 0, "Each term ×2 + 1: 63×2+1 = 127."),
 ("Find the next term: 2, 6, 12, 20, 30, ?", "40 | 42 | 44 | 36", 1, "n(n+1): 6×7 = 42."),
 ("Find the missing term: 1, 8, 27, ?, 125", "64 | 81 | 72 | 100", 0, "Cubes: 4³ = 64."),
 ("Next term: 5, 11, 23, 47, ?", "94 | 95 | 96 | 93", 1, "×2 + 1: 47×2+1 = 95."),
 ("Next term: 2, 3, 5, 7, 11, 13, ?", "15 | 17 | 19 | 16", 1, "Prime numbers; next prime after 13 is 17."),
 ("Find the wrong term: 1, 4, 9, 16, 24, 36", "4 | 16 | 24 | 36", 2, "Squares: 25 should be in place of 24."),
 ("Next letters: AZ, BY, CX, ?", "DV | DW | EW | DX", 1, "First letter +1, second letter −1 (opposites): D and W."),
 ("Next term: 4, 6, 9, 13.5, ?", "18 | 20.25 | 19.5 | 21", 1, "×1.5 each time: 13.5×1.5 = 20.25."),
 ("Next: 6, 12, 21, 33, ?", "45 | 48 | 50 | 46", 1, "Differences 6, 9, 12, 15 → 33+15 = 48."),
 ("Next term: B, E, H, K, ?", "M | N | O | L", 1, "+3 each: K(11)+3 = N(14)."),
 ("Next: 1, 2, 6, 24, 120, ?", "600 | 720 | 840 | 620", 1, "Factorials: 6! = 720."),
 ("Next: 7, 10, 8, 11, 9, 12, ?", "10 | 13 | 7 | 11", 0, "Alternating +3, −2: 12 − 2 = 10."),
])

mcqs("r-coding", [
 ("If MANGO is written as NBOHP, how is APPLE written?", "BQQMF | BQPMF | BQQME | CQQMF", 0, "Each letter shifted +1."),
 ("If CAT = 24 (sum of letter positions), DOG = ?", "26 | 25 | 27 | 24",0, "D4 + O15 + G7 = 26."),
 ("In a code, ROSE is written as 6821, CHAIR is 73456 and PREACH is 961473. How is SEARCH written?", "214673 | 214763 | 216473 | 246173", 0, "S=2, E=1, A=4, R=6, C=7, H=3 → 214673."),
 ("If ‘sky’ is ‘sea’, ‘sea’ is ‘water’, ‘water’ is ‘air’, ‘air’ is ‘cloud’, where do fish live?", "sea | water | air | cloud", 2, "Fish live in water, and water is called ‘air’."),
 ("In a code, ‘GOLD’ is written ‘TLOW’ (opposite letters). How is ‘BEAT’ written?", "YVZG | YUZG | XVZG | YVAG", 0, "Opposites: B↔Y, E↔V, A↔Z, T↔G."),
 ("If ‘pit nat sa’ means ‘eat good food’ and ‘sa lot mit’ means ‘good red apple’, which word means ‘good’?", "pit | sa | nat | lot", 1, "‘sa’ is common to both sentences, like ‘good’."),
 ("If TEACHER is coded as VGCEJGT, how is CHILD coded?", "EJKNF | EJKMF | DJKNF | EIKNF", 0, "Each letter +2: C→E, H→J, I→K, L→N, D→F."),
 ("If 2 × 3 = 13 and 3 × 4 = 25, then 4 × 5 = ?", "41 | 40 | 20 | 39", 0, "Pattern a² + b²: 4² + 5² = 41."),
])

mcqs("r-blood", [
 ("Pointing to a man, Rita says, “He is the son of my mother’s only son.” How is the man related to Rita?", "Brother | Nephew | Son | Cousin", 1, "Mother’s only son = Rita’s brother; his son = Rita’s nephew."),
 ("A is B’s sister. C is B’s mother. D is C’s father. E is D’s mother. How is A related to D?", "Granddaughter | Daughter | Grandmother | Niece", 0, "A is C’s daughter, C is D’s daughter → A is D’s granddaughter."),
 ("Introducing a woman, Amit says, “Her mother is the only daughter of my mother.” How is Amit related to the woman?", "Brother | Maternal uncle | Father | Cousin", 1, "Only daughter of Amit’s mother = Amit’s sister; her daughter’s maternal uncle is Amit."),
 ("If P + Q means P is husband of Q, P − Q means P is sister of Q, P × Q means P is son of Q, what does A + B − C mean?", "A is brother-in-law of C | A is father of C | A is uncle of C | A is son of C", 0, "A is husband of B, B is sister of C → A is C’s brother-in-law."),
 ("X’s father’s only son’s wife is Y. How is Y related to X?", "Sister | Wife | Sister-in-law or wife | Mother", 2, "Father’s only son could be X himself (then Y is wife) or, if X is female, her brother (Y is sister-in-law). Gender not given."),
 ("Pointing to a photo, a man says, “His mother is the only daughter of my father.” The man in the photo is the speaker’s:", "Son | Nephew | Brother | Cousin", 1, "Only daughter of speaker’s father = speaker’s sister; her son = speaker’s nephew."),
])

mcqs("r-direction", [
 ("Ram walks 3 km North, turns right and walks 4 km. How far is he from the start?", "7 km | 5 km | 1 km | 6 km", 1, "√(3²+4²) = 5 km."),
 ("Facing North, a man turns 90° clockwise, then 180° anticlockwise. Which direction does he face now?", "East | West | South | North", 1, "N → E (clockwise 90) → W (180)."),
 ("One morning after sunrise, Suresh stood facing a pole. The shadow of the pole fell exactly to his right. Which direction was he facing?", "East | West | South | North", 2, "Morning shadow falls West. If West is on his right, he faces South."),
 ("A walks 10 m South, turns left and walks 6 m, turns left and walks 10 m. Where is he with respect to start?", "6 m East | 6 m West | 10 m North | 4 m East", 0, "South 10, left (East) 6, left (North) 10 → net 6 m East."),
 ("A clock shows 3:00 and the minute hand points North. Which direction does the hour hand point?", "South | East | West | North-East", 1, "12 at North → 3 is East."),
 ("Starting from point P, Ravi walks 5 km East, 3 km North, 2 km West and 3 km South. Distance from P?", "3 km | 2 km | 5 km | 7 km", 0, "Net: East 3, North 0 → 3 km."),
])

mcqs("r-syllogism", [
 ("Statements: All pens are books. All books are tables. Conclusions: I. All pens are tables. II. Some tables are pens.", "Only I follows | Only II follows | Both follow | Neither follows", 2, "All + All = All (I). Converse of I gives II."),
 ("Statements: Some cats are dogs. No dog is a rat. Conclusions: I. Some cats are not rats. II. No cat is a rat.", "Only I follows | Only II follows | Both follow | Neither follows", 0, "Some + No = Some-not: cats that are dogs are not rats."),
 ("Statements: Some boys are girls. Some girls are teachers. Conclusions: I. Some boys are teachers. II. No boy is a teacher.", "Only I | Only II | Either I or II | Neither", 2, "Two particulars: no definite conclusion, but I and II form a complementary pair."),
 ("Statements: No apple is a mango. All mangoes are fruits. Conclusion: I. Some fruits are not apples.", "Follows | Does not follow | Probably true | Data inadequate", 0, "No + All (reversed) → Some fruits (the mangoes) are not apples."),
 ("Statements: All doctors are educated. Some educated are rich. Conclusion: Some doctors are rich.", "Follows | Does not follow | Definitely false | Either", 1, "The rich-educated part may not include doctors."),
 ("Which conclusion is always valid from ‘All A are B’?", "All B are A | Some B are A | No B is A | Some A are not B", 1, "Conversion of a universal affirmative gives a particular: Some B are A."),
])

mcqs("r-arrange", [
 ("Five people sit in a row facing North. A is to the right of B, E is to the left of C and right of A, B is right of D. Who is in the middle?", "A | B | E | C", 0, "Order (left→right): D B A E C. Middle = A."),
 ("In a circular table of 6 people facing the centre, how many different seating arrangements are possible?", "720 | 120 | 60 | 24", 1, "(n−1)! = 5! = 120."),
 ("Six friends sit in a circle facing the centre. P is to the immediate left of Q. For people facing the centre, immediate left means:", "Clockwise neighbour | Anticlockwise neighbour | Opposite seat | Cannot say", 0, "Facing centre, left = clockwise."),
 ("In a row of 40 students, Ram is 15th from the left. His position from the right is:", "25th | 26th | 24th | 27th", 1, "Right position = 40 − 15 + 1 = 26."),
 ("In a queue, A is 10th from the front and 15th from the back. How many people are in the queue?", "25 | 24 | 26 | 23", 1, "10 + 15 − 1 = 24."),
])

mcqs("r-ds", [
 ("Question: What is x? I. x² = 16. II. x > 0. Which is correct?", "I alone sufficient | II alone sufficient | Both together needed | Neither sufficient", 2, "I gives ±4; II picks +4. Both needed."),
 ("In a pie chart of a ₹ 72,000 budget, ‘Rent’ has a 90° sector. Rent is:", "₹ 18,000 | ₹ 20,000 | ₹ 24,000 | ₹ 16,000", 0, "90/360 × 72,000 = 18,000."),
 ("Sales rose from 200 units to 250 units. Percentage increase:", "20% | 25% | 50% | 30%", 1, "50/200 × 100 = 25%."),
 ("Question: Is integer n even? I. n² is even. II. n + 1 is odd.", "I alone | II alone | Either alone sufficient | Both needed", 2, "Each statement alone proves n is even."),
 ("If a sector in a pie chart represents 15% of total, its angle is:", "45° | 54° | 60° | 36°", 1, "0.15 × 360 = 54°."),
])

mcqs("r-quant", [
 ("A price rises 20% and then falls 20%. Net change:", "No change | 4% decrease | 4% increase | 2% decrease", 1, "20 − 20 − 400/100 = −4%."),
 ("Simple interest on ₹ 5,000 at 8% per annum for 3 years:", "₹ 1,200 | ₹ 1,000 | ₹ 1,500 | ₹ 1,300", 0, "5000×8×3/100 = 1200."),
 ("Difference between CI and SI on ₹ 10,000 for 2 years at 10%:", "₹ 100 | ₹ 200 | ₹ 50 | ₹ 110", 0, "P(R/100)² = 10000 × 0.01 = 100."),
 ("A can do a work in 10 days and B in 15 days. Together they finish in:", "6 days | 5 days | 8 days | 12.5 days", 0, "10×15/25 = 6."),
 ("A car goes A→B at 40 km/h and returns at 60 km/h. Average speed:", "50 km/h | 48 km/h | 45 km/h | 52 km/h", 1, "2×40×60/100 = 48."),
 ("72 km/h in m/s is:", "20 | 25 | 18 | 15", 0, "72 × 5/18 = 20."),
 ("A 150 m train at 54 km/h crosses a pole in:", "10 s | 12 s | 15 s | 9 s",0, "54 km/h = 15 m/s; 150/15 = 10 s."),
 ("Angle between clock hands at 3:40:", "130° | 120° | 140° | 150°", 0, "|90 − 220| = 130°."),
 ("How many times do the hands of a clock coincide in a day (24 hours)?", "24 | 22 | 44 | 11", 1, "11 times in 12 hours → 22 in a day."),
 ("Which of these is a leap year?", "1900 | 2100 | 2000 | 1800", 2, "Century years must be divisible by 400."),
 ("Two dice are thrown. Probability that the sum is 7:", "1/6 | 1/12 | 5/36 | 7/36", 0, "6 favourable of 36."),
 ("Cost price ₹ 400, selling price ₹ 500. Profit %:", "20% | 25% | 30% | 15%", 1, "100/400 = 25%."),
 ("Average of first 10 natural numbers:", "5 | 5.5 | 6 | 4.5", 1, "(1+10)/2 = 5.5."),
 ("Ratio of A:B = 2:3 and B:C = 4:5. A:B:C =", "8:12:15 | 2:3:5 | 8:12:10 | 6:9:10", 0, "Make B common (12): 8:12:15."),
 ("If 1 January 2023 was a Sunday, 1 January 2024 was a:", "Monday | Tuesday | Sunday | Saturday", 0, "2023 is not leap → 1 odd day → Monday."),
 ("A sum doubles in 5 years at simple interest. Rate per annum:", "10% | 20% | 15% | 25%", 1, "Interest = P in 5 years → R = 100/5 = 20%."),
])
