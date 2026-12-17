import sys, json, collections
sys.path.insert(0,'content')
import lib
for m in ['c1_reasoning','c2_gk','c3_dbms','c4_networks','c5_sad','c6_prog','c7_extra','c8_gen','c9_syllabus','c10_bank_db_cn','c11_bank_sad_prog','c12_bank_gk','x1_reason_gk','x2_db_cn','x3_sad_prog']: __import__(m)
tids={t['id'] for t in lib.TOPICS}
for q in lib.MCQS: assert q['t'] in tids, q['t']
# dedupe check
seen=collections.Counter(q['q'] for q in lib.MCQS); d=[k for k,v in seen.items() if v>1]; assert not d, d
import random
_r=random.Random(77)
for q in lib.MCQS:
    if q['l']!='gen':
        idx=list(range(4)); _r.shuffle(idx); o=[q['o'][i] for i in idx]; q['a']=idx.index(q['a']); q['o']=o
import re as _re
def _num(x):
    m=_re.match(r'^[₹ ]*(-?[\d,]*\.?\d+)',x.strip())
    return float(m.group(1).replace(',','')) if m else None
for q in lib.MCQS:
    ns=[_num(o) for o in q['o']]
    if all(n is not None for n in ns) and len(set(ns))==4 and all(_re.sub(r'[-\d,.₹ ]','',o)==_re.sub(r'[-\d,.₹ ]','',q['o'][0]) for o in q['o']):
        c=q['o'][q['a']]; q['o']=sorted(q['o'],key=_num); q['a']=q['o'].index(c)
cnt=collections.Counter()
for q in lib.MCQS:
    cnt[q['t']]+=1; q['id']=f"{q['t']}:{cnt[q['t']]}"
missing=[t['id'] for t in lib.TOPICS if t['id'] not in lib.EXTRAS]; assert not missing, missing
for t in lib.TOPICS: t['x']=lib.EXTRAS[t['id']]
data={"syllabus":lib.SYLLABUS,"subjects":lib.SUBJECTS,"topics":lib.TOPICS,"mcqs":lib.MCQS,"fullforms":lib.FULLFORMS}
json.dump(data,open('../data/content.json','w'),ensure_ascii=False,separators=(',',':'))
c=collections.Counter(next(t['subject'] for t in lib.TOPICS if t['id']==q['t']) for q in lib.MCQS)
print(len(lib.TOPICS),'topics',len(lib.MCQS),'mcqs',len(lib.FULLFORMS),'fullforms',dict(c))
# answer position balance
print(collections.Counter(q['a'] for q in lib.MCQS))
