from lib import X

X("r-series", """
Series | An ordered list of numbers or letters that follows a fixed rule.
Arithmetic progression (AP) | Each term = previous term + a constant difference d. nth term = a + (n − 1)d.
Geometric progression (GP) | Each term = previous term × a constant ratio r. nth term = a·rⁿ⁻¹.
Second-order difference | The difference of the differences; constant second differences mean a quadratic (n² type) pattern.
Alternate series | Two independent series interleaved at odd and even positions.
Wrong term | The single term that breaks the rule every other term follows.
Letter position | A = 1 … Z = 26; reverse position = 27 − position.
""", r"""
**Example 1 — differences.** 4, 7, 12, 19, 28, ?
Differences: 3, 5, 7, 9 → next difference 11 → **39**.

**Example 2 — mixed operation.** 2, 5, 11, 23, 47, ?
Each term ×2 + 1 → 47 × 2 + 1 = **95**.

**Example 3 — alternate series.** 3, 20, 6, 17, 12, 14, ?
Odd positions 3, 6, 12 (×2) → next **24**. (Even positions 20, 17, 14 fall by 3.)

**Example 4 — wrong term.** 2, 6, 18, 54, 160, 486
Rule ×3: 54 × 3 = 162, so **160** is wrong.

**Example 5 — letters.** C, F, I, L, ?  (+3 each) → L(12) + 3 = O(15) → **O**.
""", """
Find the next term | 5, 10, 20, 40, ? | Try differences, then ratios, then squares/cubes.
Find the missing term in the middle | 3, 9, ?, 81, 243 | Work from both ends; the rule must fit every term.
Find the wrong term | 1, 3, 7, 15, 32, 63 | Test the rule on every pair; only one term breaks it.
Letter series | AZ, BY, CX, ? | Write positions; check opposites (sum 27).
Mixed letter–number series | A1, C3, E5, ? | Treat letters and numbers as two separate series.
""")

X("r-coding", """
Coding–decoding | Converting a word/number into a code by a fixed rule, and reading it back.
Forward shift | Each letter moved ahead by k positions (A+2 = C).
Backward shift | Each letter moved back by k positions (D−1 = C).
Opposite letter | Letter whose position adds to 27 with it (A↔Z, M↔N).
Substitution coding | Objects are given other objects’ names; answer with the new name.
Sentence (word) coding | Common words in two sentences map to the common code words.
""", r"""
**Example 1 — shift.** If DELHI → EFMIJ, then PATNA → ?
Every letter +1 → **QBUOB**.

**Example 2 — reverse + shift.** If CAT → GDX (+4, +3, +4)? Look carefully: C+4=G, A+3=D, T+4=X — alternating shifts. Always check every letter, not just the first.

**Example 3 — sentence coding.**
‘tom ka pa’ = ‘eat fresh fruit’, ‘ka ja mo’ = ‘fresh juice daily’ → ‘ka’ = **fresh** (common to both).

**Example 4 — substitution.** If water is ‘milk’, milk is ‘oil’, oil is ‘honey’ — what do we drink when thirsty? Water, which is called **milk**.
""", """
Word coded by letter shift | If CODE is DPEF, how is DATA written? | Find the shift of each letter separately.
Opposite-letter coding | If GIRL is TRIO, how is BOY written? | Opposites add to 27.
Number coding of words | If CAT = 24, what is DOG? | Sum, product or position-based.
Sentence coding | Which code means ‘fresh’? | Compare two sentences; common word ↔ common code.
Substitution | If sky is sea, where do fish live? | Answer with the substituted name.
""")

X("r-blood", """
Paternal | Related through the father (paternal uncle = father’s brother).
Maternal | Related through the mother (maternal uncle = mother’s brother).
Sibling | Brother or sister.
Spouse | Husband or wife.
Nephew / niece | Son / daughter of one’s brother or sister.
Cousin | Child of one’s uncle or aunt.
Brother-in-law | Spouse’s brother, or sister’s husband.
Sister-in-law | Spouse’s sister, or brother’s wife.
Generation gap | Grandparents are +2 generations, parents +1, children −1.
""", r"""
**Example 1 — pointing.** Pointing to a man, Neha says, “His father is the only son of my father.”
Only son of Neha’s father = Neha’s brother. The man is his son → Neha’s **nephew**.

**Example 2 — coded relations.** A + B = A is father of B; A − B = A is wife of B; A × B = A is brother of B.
P × Q + R means P is Q’s brother and Q is R’s father → P is R’s **uncle (paternal)**.

**Example 3 — family tree.** Six members: A is B’s husband; C is A’s son; D is C’s sister. How is B related to D? A and B are husband and wife; C and D are their children → B is D’s **mother**.

```mermaid
flowchart TD
  A["A (+)"] --- B["B (−)"]
  A --> C["C (+)"]
  A --> D["D (−)"]
```
""", """
Pointing / introduction | “She is the daughter of my grandfather’s only son.” How is she related? | Start from the end of the sentence and move back.
Coded relations | If P + Q means P is father of Q … what does A × B + C mean? | Decode one symbol at a time; draw as you go.
Family puzzle | Six members, three generations — who is the grandmother? | Draw the tree with + and − signs.
Gender doubt | X’s father’s only son’s wife is Y. Y is X’s? | If gender isn’t stated, keep both options open.
Count members | How many male members are there? | Count only after the tree is complete.
""")

X("r-direction", """
Cardinal directions | North, South, East, West.
Ordinal (intercardinal) directions | North-East, North-West, South-East, South-West — midway between cardinals.
Clockwise turn | Turning right (N → E → S → W).
Anticlockwise turn | Turning left (N → W → S → E).
Displacement | Straight-line distance from the start, found with Pythagoras: √(x² + y²).
Shadow rule | Morning sun in the East → shadow to the West; evening → shadow to the East.
""", r"""
**Example 1.** A man walks 6 km North, 8 km East. Distance from start = √(36 + 64) = **10 km**, direction **North-East**.

**Example 2 — turns.** Facing West, turn 90° clockwise → North; turn 135° anticlockwise → South-West.

**Example 3 — shadow.** At 5 pm, Rita’s shadow falls to her right. Evening shadow points East; East on her right → she faces **North**.

**Example 4 — net movement.** 5 km East, 3 km North, 5 km West, 7 km South → net 4 km **South**.
""", """
Final distance | Walks 3 km N, 4 km E — how far from start? | Track net N–S and E–W, then Pythagoras.
Final direction | In which direction is he from the start? | Use the sign of net x and y.
Turning problems | Facing East, turns 135° anticlockwise — facing? | Clockwise = right, 45° steps.
Shadow problems | Morning; shadow on the left — facing? | Sun East in morning; shadow opposite the sun.
Changed directions | If North-East becomes West, what does South become? | Find the rotation, apply it to the asked direction.
""")

X("r-syllogism", """
Syllogism | Deductive reasoning from two or more statements (premises) to a conclusion.
Universal affirmative (A) | “All A are B.”
Universal negative (E) | “No A is B.”
Particular affirmative (I) | “Some A are B.”
Particular negative (O) | “Some A are not B.”
Complementary pair | Two conclusions about the same pair where one must be true (“Some A are B” / “No A is B”) → “Either I or II”.
Possibility conclusion | “All A can be B” / “Some A being B is a possibility” — true if at least one diagram allows it.
""", r"""
**Example 1.** All roses are flowers. Some flowers are red.
I. Some roses are red — **does not follow** (the red flowers may not be roses).
II. Some flowers are roses — **follows** (conversion of an A statement).

**Example 2.** No cat is a dog. All dogs are pets.
I. Some pets are not cats — **follows** (the dogs among pets aren’t cats).

**Example 3 — possibility.** All books are pens. Some pens are pencils.
“All books can be pencils” — **follows as a possibility** (no statement forbids it).
""", """
Two-statement conclusions | All pens are books; all books are tables — which follow? | Draw minimum-overlap Venn diagrams.
Either–or | Some A are B; some B are C — I. Some A are C; II. No A is C | Look for complementary pairs.
Possibility | Can all A be C? | True unless a statement makes it impossible.
Three statements | All A are B, some B are C, no C is D | Combine two at a time.
Statement–assumption / course of action | Is the assumption implicit? | Ask: must it be true for the statement to make sense?
""")

X("r-arrange", """
Linear arrangement | People sit in a straight row; ends are “extreme left/right”.
Circular arrangement | People sit around a table, facing the centre or outward.
Immediate left/right | The seat directly next to the person, with no one in between.
Facing centre | Left = clockwise; right = anticlockwise.
Ranking | Position from top + position from bottom − 1 = total.
Puzzle grid | A table of people × attributes filled by elimination.
""", r"""
**Example 1 — linear.** P, Q, R, S, T face North. R is in the middle. P is at the left end. S is right of R, T is right of S.
Order: **P Q R S T** → Q is second from left.

**Example 2 — circular.** A, B, C, D sit facing the centre. A is opposite C. B is to the left of A. Facing centre, left = clockwise → going clockwise: A, B, C, D.

**Example 3 — ranking.** Raj is 12th from the top and 23rd from the bottom → total = 12 + 23 − 1 = **34**.

**Example 4 — interchange.** In a row, A is 10th from left, B 15th from right; after swapping, A is 18th from left. Total = 18 + 15 − 1 = **32**.
""", """
Who sits in the middle / at the ends | Five people in a row — who is in the middle? | Fix definite clues first.
Neighbours in a circle | Who is to the immediate right of D? | Remember facing direction.
Count arrangements | How many ways can 6 sit around a table? | (n − 1)!
Rank & total | 15th from left in 40 — position from right? | Total − position + 1.
Attribute puzzle | Who likes cricket and lives on floor 3? | Make a person × attribute grid.
""")

X("r-ds", """
Data sufficiency | Deciding whether the given statements are enough to answer a question — without fully solving it.
Statement alone sufficient | The question can be answered using only that statement.
Both together | Neither statement alone works, but combined they do.
Data interpretation (DI) | Answering questions from tables, bar graphs, pie charts or line graphs.
Pie chart angle | Value / total × 360°.
Percentage change | (New − Old) / Old × 100.
""", r"""
**Example 1 — DS.** What is the value of a + b? I. a = 5. II. b = 2a − 4.
Neither alone gives a + b; together a = 5, b = 6 → **both needed**.

**Example 2 — DS.** Is x > 0? I. x² = 9. II. x³ = 27.
I gives ±3 (not sufficient); II gives 3 → **II alone sufficient**.

**Example 3 — DI.** A company’s sales: 2022 = 250, 2023 = 300 (₹ lakh). Growth = 50/250 × 100 = **20%**.

**Example 4 — pie chart.** Education gets 72° of a ₹ 50,000 budget → 72/360 × 50,000 = **₹ 10,000**.
""", """
DS standard 5-option | Is n even? I. n² even. II. n + 1 odd. | Check each statement alone first.
Percentage growth from a table | Growth from 2022 to 2023? | (new − old)/old.
Ratio from a bar graph | Ratio of sales A to B in 2021? | Read carefully; simplify.
Pie chart value | Sector 54° of ₹ 20,000 — amount? | Angle/360 × total.
Average across years | Average production 2019–2023? | Add, divide by count.
""")

X("r-quant", """
Percentage | A fraction out of 100.
Cost price (CP) / Selling price (SP) | Price paid / price received. Profit % is always on CP.
Simple interest | Interest only on the principal: P·R·T/100.
Compound interest | Interest on principal + accumulated interest: P(1 + R/100)ⁿ − P.
Average | Sum of values / number of values.
Ratio | Comparison of two quantities by division (a : b).
Relative speed | Same direction: u − v; opposite: u + v.
Probability | Favourable outcomes / total equally likely outcomes (0 to 1).
""", r"""
**Example 1 — profit.** CP ₹ 800, SP ₹ 920 → profit 120 → 120/800 × 100 = **15%**.

**Example 2 — CI.** ₹ 5,000 at 10% for 2 years → 5000 × 1.21 = 6050 → CI = **₹ 1,050**.

**Example 3 — time & work.** A: 12 days, B: 24 days → 1/12 + 1/24 = 3/24 = 1/8 → **8 days**.

**Example 4 — trains.** Two trains 120 m and 180 m at 50 and 40 km/h in opposite directions → relative 90 km/h = 25 m/s → (120 + 180)/25 = **12 s**.

**Example 5 — clock.** At 9:30 → |30×9 − 5.5×30| = |270 − 165| = **105°**.

**Example 6 — probability.** A card from 52 → P(king) = 4/52 = **1/13**.
""", """
Percentage & successive change | +20% then −10%: net? | a + b + ab/100.
Profit & loss / discount | Marked ₹ 500, 10% discount, profit 12.5% — CP? | Profit on CP, discount on MP.
SI / CI | Difference of CI and SI for 2 years? | P(R/100)².
Time & work / pipes | A in 10, B in 15 days — together? | Add 1/a + 1/b.
Speed, trains, boats | Train crosses a platform — time? | Add both lengths; convert km/h × 5/18.
Clock & calendar | Angle at 4:20? Day on 15 Aug 1947? | |30H − 5.5M|; count odd days.
Probability | Two dice sum 8? | List outcomes; 36 total.
""")

X("g-raj-hist", """
Kalibangan | Harappan-era site on the Ghaggar in Hanumangarh; ploughed field, fire altars.
Ahar culture | Copper-age (Chalcolithic) culture near Udaipur on the Banas.
Chauhans | Rajput dynasty of Sambhar/Ajmer; Prithviraj Chauhan III is the best known ruler.
Guhilas / Sisodiyas | Ruling house of Mewar (Chittorgarh, later Udaipur).
Rathores | Ruling house of Marwar (Jodhpur) and Bikaner.
Jauhar | Mass self-immolation by Rajput women to avoid capture.
Praja Mandal | People’s associations demanding responsible government in princely states (1930s–40s).
Integration of Rajasthan | Merger of 19 princely states, 3 chiefships and Ajmer-Merwara in 7 stages (1948–1956).
""", r"""
**Example timeline question.** Arrange in order: Khanwa (1527), Haldighati (1576), Second Tarain (1192), Chittor siege by Alauddin (1303).
Order: **Tarain → Chittor → Khanwa → Haldighati**.

**Example match.** Fort – builder: Mehrangarh – Rao Jodha; Kumbhalgarh – Rana Kumbha; Junagarh (Bikaner) – Raja Rai Singh; Amer – Raja Man Singh I.

**Example peasant movements.** Bijolia (Bhilwara) – Sitaram Das, later Vijay Singh Pathik and Manikya Lal Verma; Eki (Mewar) – Motilal Tejawat; Bhil reform & Mangarh – Govind Guru.
""", """
Battle and year | Battle of Haldighati was fought in? | Memorise 1192, 1303, 1527, 1576.
Fort / city and founder | Who founded Bikaner? | Pair each city with its founder.
Freedom movement & peasants | Eki movement was led by? | Link movement ↔ leader ↔ region.
Integration stages | Rajasthan Day is celebrated on? | 30 March 1949; final stage 1 Nov 1956.
Chronology | Arrange these events in order. | Anchor with 3–4 dates you’re sure of.
""")

X("g-raj-geo", """
Aravalli | One of the world’s oldest fold mountain ranges, running SW–NE across Rajasthan.
Thar Desert | The Great Indian Desert in western Rajasthan.
Inland drainage | Rivers that never reach the sea (e.g. Luni ends in the Rann of Kutch).
Saline lake | Lake with high salt content (Sambhar, Didwana, Pachpadra).
Ramsar site | Wetland of international importance (Keoladeo, Sambhar).
Tiger reserve | Protected area for tigers (Ranthambore, Sariska, Mukundra Hills, Ramgarh Vishdhari, Dholpur–Karauli).
""", r"""
**Example — rivers.** Chambal: rises near Mhow (MP), flows through Kota, perennial, dams: Gandhi Sagar, Rana Pratap Sagar, Jawahar Sagar, Kota barrage.
Mahi: crosses the Tropic of Cancer twice; Mahi Bajaj Sagar dam in Banswara.

**Example — minerals.** Zinc–lead: Zawar, Rampura-Agucha; Copper: Khetri; Marble: Makrana; Gypsum: Bikaner, Nagaur.

**Example — matching.** Bhadla Solar Park – Jodhpur; Keoladeo – Bharatpur; Desert NP – Jaisalmer/Barmer; Guru Shikhar – Sirohi.
""", """
Physical features | Highest peak of the Aravallis? | Guru Shikhar ~1722 m.
Rivers & dams | Which river crosses the Tropic of Cancer twice? | Mahi.
Lakes | Largest inland saline lake? | Sambhar.
Wildlife & parks | Keoladeo NP is in which district? | Make a park–district list.
Minerals & energy | Zawar is famous for which mineral? | Zinc–lead.
Administration | How many districts/divisions does Rajasthan have now? | 41 and 7 (since Dec 2024).
""")

X("g-raj-culture", """
Phad | Scroll painting of folk deities (Pabuji, Devnarayan) from Shahpura/Bhilwara.
Pichhwai | Cloth painting hung behind Shrinathji in Nathdwara.
Ghoomar | Graceful circular dance of Rajput women.
Kalbeliya | Snake-charmer community dance; on UNESCO’s intangible heritage list (2010).
Folk deities (Lok Devta) | Pabuji, Gogaji, Tejaji, Ramdevji, Devnarayanji, Mallinathji.
Vidhan Sabha | Rajasthan’s unicameral legislature with 200 members.
RPSC | Rajasthan Public Service Commission, Ajmer, constituted under Articles 315–323.
""", r"""
**Example match — dance ↔ community.** Ghoomar – Rajput women; Gair – Bhil men; Terah Taali – Kamad; Chari – Gujjar women (Kishangarh); Kalbeliya – Kalbeliya.

**Example — fairs.** Pushkar (Kartik Purnima), Ramdevra (Bhadrapad), Baneshwar (Dungarpur, ‘Kumbh of tribals’), Desert Festival (Jaisalmer, Magh).

**Example — polity.** Lok Sabha 25, Rajya Sabha 10, Vidhan Sabha 200; High Court principal seat Jodhpur, bench Jaipur; first Panchayati Raj: Nagaur, 2 Oct 1959.
""", """
Dance ↔ community | Terah Taali is performed by? | Make a two-column list.
Painting school | Bani Thani belongs to which school? | Kishangarh.
Fairs & festivals | Baneshwar fair is held in? | Link fair ↔ place ↔ month.
Folk deities | Ramdevji’s temple is at? | Runicha/Ramdevra.
State polity | Number of Vidhan Sabha seats? / RPSC HQ? | Numbers and seats.
""")

X("g-india", """
Fundamental Rights | Part III, Articles 12–35; justiciable rights.
Directive Principles | Part IV, Articles 36–51; guidelines for the state, not enforceable in court.
Fundamental Duties | Article 51A, added by the 42nd Amendment (1976).
Writs | Orders under Articles 32/226: habeas corpus, mandamus, prohibition, certiorari, quo warranto.
IT Act 2000 | India’s cyber law covering e-signatures, cyber offences and intermediaries.
UPI | Unified Payments Interface, NPCI’s real-time payment system.
""", r"""
**Example — articles.** 14 equality · 19 freedoms · 21 life & liberty · 32 constitutional remedies · 52 President · 280 Finance Commission · 315 PSCs · 324 Election Commission · 356 President’s rule · 368 amendment.

**Example — amendments.** 42nd (1976) “mini-constitution”, added Fundamental Duties · 73rd/74th (1992) Panchayats & Municipalities · 86th (2002) Article 21A education · 101st (2016) GST.

**Example — digital governance.** DigiLocker (documents), UMANG (services), BHIM (UPI), CERT-In (cyber incidents), Aadhaar (UIDAI, 12 digits).
""", """
Article ↔ subject | Article 32 deals with? | Learn ~15 key articles.
Amendments | Fundamental Duties were added by? | 42nd Amendment.
Constitutional bodies | Who appoints the State PSC chairman? | Governor (Article 316).
Digital India & IT law | Section 66A was struck down in which case? | Shreya Singhal, 2015.
Organisations | UPI is operated by? | NPCI.
""")

X("g-ca", """
Current affairs | Recent events (usually last 12–18 months before the exam) in government, economy, defence, awards, sports and science.
State budget | Annual financial statement of the state presented in the Vidhan Sabha by the Finance Minister.
GSDP | Gross State Domestic Product — total value of goods and services produced in the state.
Military exercise | Planned training operation; often named and held at ranges like Pokhran or Mahajan.
Scheme | Government programme with a name, target group, benefit and start date.
""", r"""
**How to note a current-affairs item (example):**
| Field | Entry |
|---|---|
| What | Exercise Agni Varsha 2026 |
| Who | Indian Army |
| Where | Pokhran Field Firing Range, Jaisalmer |
| Key fact | Integrated fire & manoeuvre exercise |

**Example — scheme card.** Varishtha Nagrik Tirth Yatra Yojana 2026: free pilgrimage for senior citizens; 50,000 by train + 6,000 by air.

**Example — person ↔ post.** Budget 2026-27 presented by Deputy CM & Finance Minister Diya Kumari.
""", """
Who / which post | Who presented the Rajasthan Budget 2026-27? | Keep a list of current office-holders.
Where | Exercise Agni Varsha 2026 was held at? | Pokhran, Jodhpur, Jaisalmer recur often.
Numbers | Budget size / GSDP / beneficiaries? | Note one or two key numbers per item.
First / largest / ranking | First district with 100% insurance coverage? | ‘First’ facts are favourite questions.
Schemes | Which scheme gives free pilgrimages to seniors? | Scheme ↔ benefit ↔ beneficiary.
""")

X("r-analogy", """
Analogy | A pair-relationship that must be repeated in a second pair (A : B :: C : D).
Classification | Finding the one item that does not belong to the group (odd one out).
Alphanumeric series | A mixed string of letters, digits and symbols scanned for patterns.
BODMAS | Order of operations: Brackets, Orders, Division, Multiplication, Addition, Subtraction.
Coded inequality | Symbols stand for <, >, ≤, ≥, =; combine only when signs agree.
""", r"""
**Example 1 — word analogy.** Pen : Writer :: Scalpel : **Surgeon** (tool : user).

**Example 2 — number analogy.** 3 : 27 :: 5 : **125** (cube).

**Example 3 — odd one out.** 64, 125, 216, 343, 400 → all cubes except **400**.

**Example 4 — symbols.** If × means +, + means ÷, − means ×, ÷ means −: 12 + 4 × 3 − 2 ÷ 1 → 12 ÷ 4 + 3 × 2 − 1 = 3 + 6 − 1 = **8**.
""", """
Word analogy | Doctor : Hospital :: Teacher : ? | Name the relationship in a sentence.
Number / letter analogy | 4 : 16 :: 6 : ? | Squares, cubes, ×k, letter shifts.
Odd one out | Which is different: 121, 144, 169, 210? | Check prime, square, even, category.
Symbol substitution | If + means × … evaluate. | Rewrite first, then BODMAS.
Coded inequalities | If A @ B means A > B … which conclusion is true? | Decode, then chain.
""")
