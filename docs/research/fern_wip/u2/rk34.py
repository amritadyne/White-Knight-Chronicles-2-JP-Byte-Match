T1=open(__import__('os').environ['S']+'/u2/rk31.py').read(); exec(T1[:T1.index("T=[('const")])
QF=[('Sb* q = o.p; p = q; if (q) q->ad();'),('Sb* q = o.p; p = q; if (q != 0) { fn_0105b108(g_01550498_); q->m_16++; fn_0105b068(g_01550498_); }'),('p = o.p; if (p) p->ad();'),('Sb* q = o.p; if ((p = q)) q->ad();'),('set(o.p);'),('Sb* q = p = o.p; if (q) p->ad();'),('Sb* q = o.p; p = q; if (p) p->ad();'),('Sb* q = o.p; p = q; if (q) p->ad();'),('Sb* q = o.p; p = q; if (p) q->ad();')]
for qf in QF:
 for u,c in (('up() const { m_12 = g.beg; }','up();'),('up() const { m_12 = gb(); }','up();'),('up() const { u32 v = g.beg; m_12 = v; }','up();')):
  for se in ('g.beg = off; g.end = e; g.cur = off; ','s1(off, e); ','g.end = e; g.beg = off; g.cur = off; ','g.beg = off; g.cur = off; g.end = e; '):
    x=h.replace('void up() const { UP }','void '+u).replace(QF[0],qf).replace('u32 sz()','void set(Sb* q) { p = q; if (q) q->ad(); } u32 sz()')
    for a,bb in (('SZQ','const volatile'),('T1',''),('T2',''),('T3','volatile'),('CMP','this != &o'),('MUT','mutable'),('STT',se+c)): x=x.replace(a,bb)
    V.append(x+'// as ._ZN2BsC1ER2Rfjj 00b2f978\n'); N.append((qf,u,c,se))
r=tryd.score('00b2f978',V,['-O3']); print([x[0] for x in r]); 
for i in sorted(range(len(V)),key=lambda i:r[i][0])[:1]: print(N[i],r[i][0],'; '.join(r[i][1])[:1100]); open(S+'/u2/f978_c.cpp','w').write(V[i])
