import os,sys; S=os.environ['S']; W0=sys.argv[1:]; sys.argv=['x','none']; exec(open(S+'/n216.py').read())
def go3(a,sy,bodies,sub=()):
  J=[]
  for td in (0,1):
     for k,b in enumerate(bodies):
      h=loc.base(1,0,'grow').replace('@D',D)
      if td: h='#define GS_TIDY_DTOR\n'+h
      for u,v in sub: assert u in h,u; h=h.replace(u,v)
      J.append(((h+b+'\n').replace('_X','_'+a),(td,k)))
  sy=sy.replace('X',a); R=run(a,sy,J,O); keep(a,sy,'u2',R,J); print(a,[(r[0],J[r[2]][1]) for r in R][:12])
Q='struct Lf_X { Lk_X l; u32 z[21]; Ss o, n; static Lf_X* add(Lf_X* t, int c, const char* q); };\n'
LP=['if (c != 63) for (int i = 1; i <= 6; ++i) if ((((1 << i) >> 1) & c) != 0) fn_00bbece4((1 << i) >> 1, q);',
 'for (int i = 1; c != 63 && i <= 6; ++i) if ((((1 << i) >> 1) & c) != 0) fn_00bbece4((1 << i) >> 1, q);',
 'if (c != 63) { int i = 1; do { if ((((1 << i) >> 1) & c) != 0) fn_00bbece4((1 << i) >> 1, q); } while (++i <= 6); }',
 'if (c != 63) for (int i = 1; i <= 6; ++i) { int m = (1 << i) >> 1; if ((m & c) != 0) fn_00bbece4(m, q); }',
 'if (c != 63) { for (int i = 1; ; ++i) { int m = (1 << i) >> 1; if ((m & c) != 0) fn_00bbece4(m, q); if (i == 6) break; } }']
V=[]
LP+=['if (c == 63) ; else for (int i = 1; i <= 6; ++i) if ((((1 << i) >> 1) & c) != 0) fn_00bbece4((1 << i) >> 1, q);','if (c != 63) { int i = 1; for (;;) { int m = (1 << i) >> 1; if ((m & c) != 0) fn_00bbece4(m, q); if (i == 6) break; ++i; } }','if (c != 63) for (int i = 1; i != 7; ++i) { if ((((1 << i) >> 1) & c) != 0) fn_00bbece4((1 << i) >> 1, q); }']
CB='extern "C" int fn_00b9c258(const void*, const void*, sz) throw();\nstatic inline int cq_X(const Ss& s, const char* q) { u32 n0 = s.m_n, n = fn_00b93984(q); if (s.m_n < n0) n0 = s.m_n; u32 r = n0 == 0 ? 0 : fn_00b9c258(s.my(), q, n0 < n ? n0 : n); return r != 0 ? (int)r : n0 < n ? -1 : n0 == n ? 0 : 1; }\n'
for cm in (CM,CB):
 for l in LP:
  for h in ('if (c == 0) r = fn_00bbece4(63, 0); else { @L r = fn_00bbece4(63, q); }','if (c != 0) { @L r = fn_00bbece4(63, q); } else r = fn_00bbece4(63, 0);'):
   for t in ('t->n.assign(r)',):
    for d in ('const char* r = 0; if (!(q[0] == \'*\' && q[1] == 0)) { @H }','const char* r; if (q[0] == \'*\' && q[1] == 0) r = 0; else { @H }'):
     b=d.replace('@H',h.replace('@L',l))+' if (r == 0) t->n.assign("*"); else if (cq_X(t->n, "*") != 0) '+t+'; return t;'
     V.append(cm+Q+'Lf_X* Lf_X::add(Lf_X* t, int c, const char* q) { '+b+' }')
go3('00bb71ec','_ZN11Lf_X3addEPS_iPKc',V)
