import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from n701 import *
t0=J[8][0]; assert 'int er;' in t0
M='((Ii_%s*)this)'%a
i=t0.index('  E peek() const'); j=t0.index('  void inc()')
PK={
'a':'E peek() const { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) @b = 0; else @val = (E)m; @got = true; return val; }',
'b':'E peek() const { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) @b = 0; else @val = tc(m); @got = true; return val; }',
'c':'E peek() const { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) @b = 0; else { const E c = (E)m; @val = c; } @got = true; return val; }',
'd':'E peek() const { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) @b = 0; else @val = tcr(m); @got = true; return val; }',
'e':'E peek() const { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) { @b = 0; @got = true; } else { @val = (E)m; @got = true; } return val; }',
'f':'E peek() const { int m = b == 0 ? -1 : b->sgetc(); if (eqi(eof_(), m)) @b = 0; else @val = (E)m; @got = true; return val; }',
}
SG={'0':None,'1':'int sgetc() { if (0 < gn()) return ti(*gp()); return under(); }'}
ST={'0':None,'1':'E operator*() const { if (!got) return peek(); return val; }','2':'E operator*() const { return got ? val : peek(); }'}
TI={'0':None,'1':'static int ti(E c) { return (unsigned char)c; }','2':'static int ti(const E& c) { return (int)(unsigned char)c & 255; }'}
K=[]
for p in PK:
 for g in SG:
  for s in ST:
   for q in '01':
    t=t0[:i]+'  '+PK[p].replace('@',M+'->')+'\n'+t0[j:]
    t=t.replace('static inline bool eqi','static inline char tc(int c) { return (char)c; } static inline char tcr(const int& c) { return (char)c; } static inline bool eqi',1)
    if ST[s]: t=t.replace('E operator*() const { if (!got) peek(); return val; }',ST[s])
    if SG[g]: t=t.replace('int sgetc() { return 0 < gn() ? ti(*gp()) : under(); }',SG[g])
    if q=='1': t=t.replace('if (!got) peek(); if (!r.got) r.peek(); return (b == 0 && r.b == 0) || (b != 0 && r.b != 0);','if (!got) peek(); if (!r.got) r.peek(); return (!b && !r.b) || (b && r.b);')
    K.append((t,p+g+s+q))
if __name__=='__main__':
  r=shape(a,sy,K,['-O2']); print([x[:2] for x in r][:20],str(r[-1])[:200]); open(S+'/gi_%s.cpp'%a,'w').write(K[r[0][2]][0]); print(run(a,sy,K,['-O2'])[:2])
