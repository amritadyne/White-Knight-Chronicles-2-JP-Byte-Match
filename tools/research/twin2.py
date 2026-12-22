import sys,struct,bisect; sys.path.insert(0,'tools'); sys.path.insert(0,"tools/research")
from common import Original, load_functions
from shape_scan import norm, fs, m
units=[l.split() for l in open('config/units.txt') if l.strip() and not l.startswith('#')]
units=sorted([(int(u[1],16),u[0]) for u in units if len(u)>=3]); st=[u[0] for u in units]
U=lambda a: units[bisect.bisect_right(st,a)-1][1]
keys={}
for a in m:
    if a in fs and fs[a]>=24: keys.setdefault(norm(a),[]).append(a)
hits=[]
for a,s in fs.items():
    if a in m or s<24: continue
    n=norm(a)
    if n in keys: hits.append((a,s,keys[n][0],len(keys[n])))
hits.sort()
for a,s,b,c in hits: print('%08x %5d like %08x (%d) %s / %s'%(a,s,b,c,U(a),U(b)))
print(len(hits),file=sys.stderr)
