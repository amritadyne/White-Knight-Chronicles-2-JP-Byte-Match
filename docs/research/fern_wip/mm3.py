import mm2; from mm2 import CB,HV,TRAP
from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
import itertools as it
F['00b41b9c']=[(k,s.replace('int l; int c, d;','int l; int pp[2]; int c, d;')) for k,s in O['00b41b9c']]
F['00b41b9c']+=[(k+'i',s.replace('U* p = (U*)(a + 16);','U* p = (U*)(a + 16); u32 id = p->id;').replace('q->id == p->id','q->id == id').replace('q->id != p->id','q->id != id').replace('q->id = p->id','q->id = id').replace('(void*)p->id','(void*)id')) for k,s in F['00b41b9c']]
P=[]
for o in (0,1):
 for e in ('*p | *q << 16','*q << 16 | *p'):
  for pre in ('u16* p = gt + k->b[0]; p += 15; u16* q = gt + k->b[1]; q += 15;','u16* q = gt + k->b[1]; q += 15; u16* p = gt + k->b[0]; p += 15;'):
    P.append(CB(o,'extern u16 gt[] __asm__("lbl_011be370");\n'+HV+'union Hs { u16 s; u8 b[2]; };\nstruct T { char x[50]; Hs v; };')+'void f(T* t, Cb* c, Hv* k) { if (t->v.s == k->s) return; t->v.s = k->s; %s c->w(0x40320, %s); }'%(pre,e))
C('00b45c4c','P1TP2CbP2Hv',*P)
if __name__=='__main__': main()
