import sys,os,itertools
import nf2; from nf2 import *
F.clear()
from mam import main
P=[]
k0=base.index('u32 fm = '); k1=base.index('w3(c, ',k0)
tail=base[k1:]
RE='u32 re = (t->w << 16) | t->h;'
FM=['u32 fm = ((t->loc + 1) | 8 | (t->fmt << 8)) | ((t->cube << 2) | (t->dim << 4) | (t->mip << 16));','u32 fm = ((t->cube << 2) | (t->dim << 4) | (t->mip << 16)) | ((t->loc + 1) | 8 | (t->fmt << 8));','u32 fm = (t->loc + 1) | (t->cube << 2) | (t->dim << 4) | 8 | (t->fmt << 8) | (t->mip << 16);','u32 fm = (t->loc + 1) | 8 | (t->fmt << 8) | ((t->cube << 2) | (t->dim << 4) | (t->mip << 16));']
DP=['u32 dp = (t->d << 20) | t->pitch;','u32 dp = t->pitch | (t->d << 20);']
for fm in FM:
 for dp in DP:
  for re_ in (RE,'u32 re = t->h | (t->w << 16);'):
   for o in ((fm,dp,re_),(fm,re_,dp),(dp,fm,re_)):
    for tl in (0,1,2):
     t=tail
     of,rm='u32 of = t->off;','u32 rm = t->remap;'
     x=' '.join(o)
     if tl==0: x=x+' '+of+' '+rm
     if tl==1: t=t.replace(', of, fm)',', t->off, fm)').replace(', rm)',', t->remap)')
     if tl==2: x=of+' '+x+' '+rm
     for ity in ('u8','u32'):
      b=base[:k0]
      if ity=='u32': b=b.replace('stx(Ct* c, u8 i,','stx(Ct* c, u32 i,').replace('if (c->cur + 9','i &= 0xff; if (c->cur + 9')
      P.append(b+x+' '+t)
C('00b82aa4','v',*dict.fromkeys(P))
P=[]
EV='struct Fp { void (*f)(); }; '
for ty in ('void (**%s)()',):
  P.append(SA+'typedef void (*Fn)(); struct Gg { u32 z[2]; u32 a, b, c; }; extern Gg g __asm__("lbl_G");\nextern Fn t0 __asm__("lbl_T0"), te __asm__("lbl_TE");\nstruct O { u32 z[35]; u32 w140, z1, w148; };\nvoid f(O* o) { g.a = o->w148; g.b = (u32)o; g.c = o->w140; BODY }')
import nb1
if __name__=='__main__': main()
