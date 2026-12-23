from dt100 import *
from dt96 import INs,OUTs
from dt103 import L,GET,sub
if __name__=='__main__':
  flags(HK)
  CSX='extern HkLock g_list;\ntypedef HkSection<&g_list> Cs;\n'
  AL='extern "C" { void* fn_00c8f588(void*, int, int); void fn_00cb9cb8(void*); void fn_00c8f930(void*, void*, int, int); }\n'
  ROC='struct RO { u16 size; s16 refs; RO() : refs(1) {} virtual ~RO() {} void rem() { if (size) { if (--refs == 0) delete this; } } void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO*)p)->size, 1); } static void* operator new(__typeof__(sizeof(0)) n) { RO* p = (RO*)fn_00c8f588(tls_00bdd1b0_0.f_0, n, 1); p->size = n; return p; } };\nstruct Mid : RO {};\n'
  H='struct RR { int a; s16 n; u16 k; RR() { a = -47; n = 0; } };\n'
  for hi,HH in enumerate((H,H.replace('{ a = -47; n = 0; }',': a(-47), n(0) {}').replace('RR()','RR()'),H.replace('a = -47; n = 0;','n = 0; a = -47;'))):
   CL=['struct O : Mid { int mode; int n; RR h; Cs l; O() : mode(1), l(4000) { fn_00cb9cb8(&h); n = 0; } virtual ~O(); };\n','struct O : Mid { int mode; int n; RR h; Cs l; O() : l(4000) { mode = 1; fn_00cb9cb8(&h); n = 0; } virtual ~O(); };\n']
   CL+=[c.replace('O()','O(int m)').replace('mode(1)','mode(m)').replace('mode = 1','mode = m') for c in CL]
   CL+=[CL[0].replace('mode(1), ','').replace('n = 0; }','n = 0; }').replace('O() : l(4000) {','O() : l(4000) {')]
   for a in ('00c91aa8','00c925c4'):
    it=[]
    for ci,c in enumerate(CL):
     nw='new O(1)' if 'int m)' in c else 'new O'
     if a=='00c91aa8': bs=['extern "C" O* fn_00c91aa8() { return '+nw+'; }\n','extern "C" O* fn_00c91aa8() { O* o = '+nw+'; o->mode = 1; fn_00cb9cb8(&o->h); o->n = 0; return o; }\n'.replace('fn_00cb9cb8(&o->h); o->n = 0;','')]
     else: bs=['extern O* G;\nextern "C" void fn_00c925c4(int m) { if (G) G->mode = m; else { O* o = '+nw+'; o->mode = m; if (G) G->rem(); G = o; } }\n','extern O* G;\nextern "C" void fn_00c925c4(int m) { if (G) { G->mode = m; return; } O* o = '+nw+'; o->mode = m; if (G) G->rem(); G = o; }\n']
     for bi,b in enumerate(bs): it.append((f'{hi}{ci}{bi}',L+TL+AL+CSX+ROC+HH+c+b+A%(a,a)))
    r=sweep(a,it,3)
    if hi==0: show(a,r[0][2],40)
