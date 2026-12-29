import sys,re,itertools; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/000d3a10.cpp').read(); b=ns(s)
def best(L):
    global s,b
    for t in L:
        v=ns(t)
        if v<b: b=v; s=t; print(v,flush=True)
o='u32 a, b, c; if (s->g28()) { a = 2; b = 2; c = 2; } else { a = 1; b = 1; c = 3; }'; assert s.count(o)==2
P=[' '.join(x) for x in itertools.permutations(['%s = 1;','%s = 1;','%s = 3;'])]
def f(p,q): 
    A={'a':('2','1'),'b':('2','1'),'c':('2','3')}
    return 'u32 a, b, c; if (s->g28()) { '+' '.join(f'{x} = {A[x][0]};' for x in p)+' } else { '+' '.join(f'{x} = {A[x][1]};' for x in q)+' }'
pp=list(itertools.permutations('abc'))
best([s.replace(o,f(p,q)) for p in pp for q in pp])
L=['v[1].v = 1;','v[2].u = 1;','v[3].u = 1;','v[3].v = 1;']
m=re.search(r'(v\[\d\]\.[uv] = 1; ){4}',s); best([s.replace(m[0],' '.join(x)+' ') for x in itertools.permutations(L)])
m=[f'v[0].{c} = s->a[{i}][0];' for c,i in zip('xyzw',(0,1,3,4))]; o2=' '.join(m); assert o2 in s
best([s.replace(o2,' '.join(x)) for x in itertools.permutations(m)])
open('build/heron/uk/000d3a10.cpp','w').write(s); print(b)
