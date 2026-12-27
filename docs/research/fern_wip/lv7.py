from lv import *
import itertools
T={}
for a in (0xf25cd8,0xf25eb4,0xef5b98):
    ev=events(a)
    idx=[i for i,e in enumerate(ev) if e[0]=='info' and 12 not in e[2] or e[0]=='info' and e[2].get(12) and e[2][12][0]!='vt' and e[2][0][0]!='g']
    print('%08x'%a,[(i,hex(ev[i][1]),sorted((k,v[1] if v[0]!='load' else 'L') for k,v in ev[i][2].items())) for i in idx])
    if len(idx)<=5:
        for p in itertools.permutations(idx):
            e2=list(ev)
            for i,j in zip(idx,p): e2[i]=ev[j]
            try: T['%08x'%a,p]=H.source(o,e2,0,dict(flag=H.FLAG0))
            except Exception as x: print(repr(x)); break
for x in score(T)[:6]: print(x)
