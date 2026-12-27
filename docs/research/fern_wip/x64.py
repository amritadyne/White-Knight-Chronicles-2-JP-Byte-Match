from alt2 import R
import re
z=open('/tmp/claude-0/s/551377546439/scratchpad/hkok/00c90708.cpp').read()
s=open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00c8f930.cpp').read()
g=lambda t,p:re.search(p,t).group(0)
P=[r'inline void fu\(int r, void\* p, Cl cl\) \{.*?put\(p\); \}',r'inline void dx\(.*?(?=void dc\()',r'virtual void fr\(void\*\* p, .*?\);']
for p in P: s=s.replace(g(s,p),g(z,p))
f,d=g(z,P[0]),g(z,P[1])
b=d[d.index('{')+1:d.rindex('}')]
M='void Tm::dc(void* p, int n, Cl cl) { dx(p, n, cl); }'
assert M in s
out=[s]
bb=[b]
fi=f[f.index('{'):]
for m in (M,M.replace('dx(p, n, cl);',b),M.replace('dx(p, n, cl);',b.replace('fu(r, p, cl);',fi)),M.replace('dx(p, n, cl);','if (p) dy(p, n, cl);'),M.replace('dx(p, n, cl);',"void* q = p; dx(q, n, cl);"),M.replace('dx(p, n, cl);',"dx((void*)p, (int)n, (Cl)cl);")):
  for v in (0,1,2):
    t=s.replace(M,m)
    dy='inline void dy(void* p, int n, Cl cl) { '+re.sub(r'if \(p\) (\{.*\})',r'\1',b)+' } '
    t=t.replace(d,d+dy)
    if v==1: t=t.replace('l.put(p);','m_40[r].put(p);')
    if v==2: t=t.replace('void put(void* q)','void put(Fe* q)').replace('put(p)','put((Fe*)p)')
    out.append(t)
print(d,f); print(g(s,r'struct Fl \{.*?\};'))
R('00c8f930',[(open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00c8f930.cpp').read(),[])]); open('/tmp/claude-0/s/551377546439/scratchpad/keep/hj_00c8f930.cpp','w').write(s)
