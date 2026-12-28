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
B1='if ((((1 << i) >> 1) & c) != 0) fn_00bbece4((1 << i) >> 1, q);'
G='int i = 1; lp: if (i <= 6) { %s ++i; goto lp; }'%B1
G2='int i = 1; lp: %s if (++i <= 6) goto lp;'%B1
G3='int i = 1; lp: %s ++i; if (i != 7) goto lp;'%B1
F1='for (int i = 1; i <= 6; ++i) '+B1
F2='int i = 1; while (i <= 6) { %s ++i; }'%B1
RR='r = fn_00bbece4(63, q);'
for d in ('const char* r = 0; if (!(q[0] == \'*\' && q[1] == 0)) { @H }','const char* r; if (q[0] == \'*\' && q[1] == 0) r = 0; else { @H }'):
 for l in (G,G2,G3,F1,F2):
  for h in ('if (c == 0) r = fn_00bbece4(63, 0); else { if (c != 63) { @L } @R }','if (c == 0) r = fn_00bbece4(63, 0); else if (c == 63) @R else { @L @R }','if (c == 63) @R else if (c == 0) r = fn_00bbece4(63, 0); else { @L @R }','if (c == 0) r = fn_00bbece4(63, 0); else { if (c == 63) goto ex; @L ex: @R }'.replace('int i = 1;','')):
     b=d.replace('@H',h.replace('@L',l).replace('@R',RR))+' if (r == 0) t->n.assign("*"); else if (cq_X(t->n, "*") != 0) t->n.assign(r); return t;'
     if 'goto ex' in b: b='int i; '+b.replace('if (c == 63) goto ex; int i = 1;','i = 1; if (c == 63) goto ex;').replace('if (c == 63) goto ex; for (int i','if (c == 63) goto ex; for (i')
     V.append(CM+Q+'Lf_X* Lf_X::add(Lf_X* t, int c, const char* q) { '+b+' }')
go3('00bb71ec','_ZN11Lf_X3addEPS_iPKc',V)
v=V[5]; print('----',v[-500:])
A='t->n.assign(r)'
W=[v.replace(A,x) for x in (A,'t->n = r','t->n.assign((const char*)r)','{ const char* s = r; t->n.assign(s); }','t->n.assign(&r[0])','{ Ss& s = t->n; s.assign(r); }')]
W+=[x.replace('const char* r ','char* r ').replace('const char* r;','char* r;') for x in W]
W+=[v.replace('const char* r = 0; ','').replace('const char* q) {','const char* q) { const char* r = 0; ').replace('r = fn_00bbece4(63, q)','r = q = fn_00bbece4(63, q)'),v.replace(A,'t->n.assign(q)').replace('r = fn_00bbece4(63, q);','q = fn_00bbece4(63, q);').replace('r = fn_00bbece4(63, 0)','q = fn_00bbece4(63, 0)').replace('const char* r = 0;','').replace('(r == 0)','(q == 0)')]
go3('00bb71ec','_ZN11Lf_X3addEPS_iPKc',W)
