import sys,re,itertools; sys.path.insert(0,'build/heron'); from nsc import *
from concurrent.futures import ThreadPoolExecutor
s=open('build/heron/uk/000d3a10.cpp').read(); b=ns(s)
m=re.search(r'(v\[\d\]\.[uv] = 1; ){4}',s); s=s.replace(m[0],'v[1].v = 1; v[2].u = 1; v[3].u = 1; v[3].v = 1; '); s=re.sub(r'(v\[0\]\.[xyzw] = s->a\[\d\]\[0\]; ?){4}',' '.join(f'v[0].{c} = s->a[{i}][0];' for c,i in zip('xyzw',(0,1,3,4)))+' ',s); print(b,ns(s))
o=re.search(r'u32 a, b, c; if \(s->g28\(\)\) \{[^}]*\} else \{[^}]*\}',s)[0]; assert s.count(o)==2
i=s.index(o); j=s.index(o,i+5)
def f(p,q): 
    A={'a':('2','1'),'b':('2','1'),'c':('2','3')}
    return 'u32 a, b, c; if (s->g28()) { '+' '.join(f'{x} = {A[x][0]};' for x in p)+' } else { '+' '.join(f'{x} = {A[x][1]};' for x in q)+' }'
pp=list(itertools.permutations('abc'))
T=[s[:i]+f(p,q)+s[i+len(o):] for p in pp for q in pp]
T+=[s.replace(o,x) for x in ('u32 a = s->g28() ? 2 : 1, b = s->g28() ? 2 : 1, c = s->g28() ? 2 : 3;','bool t = s->g28(); u32 a = t ? 2 : 1, b = t ? 2 : 1, c = t ? 2 : 3;','u32 a = 2, b = 2, c = 2; if (!s->g28()) { a = 1; b = 1; c = 3; }','u32 a = 1, b = 1, c = 3; if (s->g28()) { a = 2; b = 2; c = 2; }','u32 a = 2, b = 2, c = 2; if (!s->g28()) { c = 3; a = 1; b = 1; }','u32 a = s->g28() ? 2 : 1; u32 b = a; u32 c = s->g28() ? 2 : 3;')]
with ThreadPoolExecutor(3) as ex: R=list(ex.map(ns,T))
k=min(range(len(T)),key=lambda x:R[x]); print(sorted(R)[:4],k); s=T[k]
o2='u16'
open('/tmp/claude-0/s/3a10b.cpp','w').write(s)
if R[k]<b: open('build/heron/uk/000d3a10.cpp','w').write(s)
