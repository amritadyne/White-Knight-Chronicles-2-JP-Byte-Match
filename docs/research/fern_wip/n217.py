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
V=[];nt=[]
for l in LP:
 for m,h in enumerate(('const char* r; if (c == 0) r = fn_00bbece4(63, 0); else { @L r = fn_00bbece4(63, q); }','const char* r; if (c != 0) { @L r = fn_00bbece4(63, q); } else r = fn_00bbece4(63, 0);','if (c == 0) q = fn_00bbece4(63, 0); else { @L q = fn_00bbece4(63, q); }','char* r; if (c != 0) { @L r = fn_00bbece4(63, q); } else r = fn_00bbece4(63, 0);')):
  r='q' if m==2 else 'r'
  for w in (0,1):
   core=h.replace('@L',l)+' if (R != 0 && cq_X(t->n, "*") == 0) ;'
   core=h.replace('@L',l)+(' if (R == 0 || cq_X(t->n, "*") != 0) t->n.assign(R);' if 0 else ' if (R == 0) t->n.assign("*"); else if (cq_X(t->n, "*") != 0) t->n.assign(R);').replace('R',r)
   if w==0: b="if (q[0] == '*' && q[1] == 0) { t->n.assign(\"*\"); return t; } "+core+' return t;'
   else: b="if (!(q[0] == '*' && q[1] == 0)) { "+core+' } else t->n.assign("*"); return t;'
   V.append(CM+Q+'Lf_X* Lf_X::add(Lf_X* t, int c, const char* q) { '+b+' }'); nt.append((m,w,l))
go3('00bb71ec','_ZN11Lf_X3addEPS_iPKc',V)
