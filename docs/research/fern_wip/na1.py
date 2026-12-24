import sys,re,os
import mz9; from mz9 import *
F.clear()
from mam import main
import itertools as it
KN='struct Ky { u32 n; void* p; };\nstruct N { u32 a, b; Ky k; };\nstruct O { u32 z[4]; u32 c; int n; N** p; };\n'
L8='for (; n; n--, x++, y++) if (*x != *y) return false; return true;'
P=[]
for ne in ('a->n != b->n','b->n != a->n'):
 for w in ('a','b'):
  for cc in ('eq(k, &(*p)->k)','eq(&(*p)->k, k)'):
   for xy in ('x, y','y, x'):
    for ab in (('a','b'),('b','a')):
     for lp in ('N** p = v->p; for (int i = 0; i < v->n; i++, p++) if (EQ) return i; return -1;','N** p = v->p; int n = v->n; for (int i = 0; i != n; i++, p++) if (EQ) return i; return -1;'):
      e='static inline bool e8(const u8* x, const u8* y, u32 n) { %s }\nstatic inline bool e64(const u64* x, const u64* y, u32 n) { %s }\n'%(L8,L8)
      e+='static inline bool eq(const Ky* a, const Ky* b) { if (%s) return false; u32 r = %s->n & 7; u32 m = %s->n >> 3; const u8* x = (const u8*)a->p + m * 8; const u8* y = (const u8*)b->p + m * 8; return e8(%s, r) && e64((const u64*)%s->p, (const u64*)%s->p, m); }\n'%(ne,w,w,xy,ab[0],ab[1])
      P.append(SA+KN+e+'int f(O* v, const Ky* k) { %s }'%lp.replace('EQ',cc))
C('00b0af38','P1OPK2Ky',*P)
P=[]
for dt in ('inline ~B() {}','virtual ~B() {}',''):
 for bc in (' : x(a) {}',' { x = a; }'):
  for lv in (0,1,2,3):
   for vd in ('virtual void v0();','virtual ~X() {}'):
    if vd!='virtual void v0();' and 'virtual' not in dt: continue
    B='struct B { %s u32 x; inline B(u32 a)%s %s };\n'%('virtual void v0();',bc,dt)
    if lv==0: M='struct M : B { inline M(u32 a) : B(a) {} %s };\n'%vd.replace('X','M')
    if lv==1: M='struct M : B { inline M(u32 a) : B(a) {} };\n'
    if lv==2: B='struct A0 { virtual void v0(); %s };\n'%dt.replace('B','A0')+'struct B : A0 { u32 x; inline B(u32 a)%s %s };\n'%(bc,vd.replace('X','B')); M='struct M : B { inline M(u32 a) : B(a) {} %s };\n'%vd.replace('X','M')
    if lv==3: M=''
    D='struct D : M { u32 f8, fc; Mm m; u32 g40, g44, g48, g52, g56; %s D(u32 a); };\nD::D(u32 a) : M(a), f8(0) { g56 = 0; g40 = 0; g44 = 0; fn_00ae7fb4(this); }'%vd.replace('X','D')
    if lv==3: D=D.replace(': M','  : B',1).replace(': M(a)',': B(a)')
    P.append(SA+H+B+M+D)
K('00ae920c','D','j',*P)
P=[]
if __name__=='__main__':
  main()
  import mz9 as z
  from hc import hc
  if 'h' in sys.argv: pass
