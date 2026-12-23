from dt100 import *
from dt103 import L
import itertools
if __name__=='__main__':
  flags(HK)
  CSX='extern HkLock g_list;\ntypedef HkSection<&g_list> Cs;\n'
  AL='extern "C" { void* fn_00c8f588(void*, int, int); void fn_00cb9cb8(void*); void fn_00c8f930(void*, void*, int, int); }\n'
  RR=['struct RR { int a; s16 n; u16 k; RR() { a = -47; n = 0; } };\n','struct RR { int a; s16 n; u16 k; RR() { n = 0; a = -47; } };\n','struct RR { int a; s16 n; u16 k; RR() { a = -47; n = 0; fn_00cb9cb8(this); } };\n']
  M='void rem() { if (size) { if (--refs == 0) delete this; } } void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((RO*)p)->size, 1); } '
  NW=['static void* operator new(__typeof__(sizeof(0)) n) { RO* p = (RO*)fn_00c8f588(tls_00bdd1b0_0.f_0, n, 1); p->size = n; return p; }','static void* operator new(__typeof__(sizeof(0)) n) { void* p = fn_00c8f588(tls_00bdd1b0_0.f_0, n, 1); ((RO*)p)->size = n; return p; }']
  ROS={'nochain':('struct RO { u16 size; s16 refs; virtual ~RO() {} '+M+'@ };\n','refs = 1; '),
       'ctor':('struct RO { u16 size; s16 refs; RO() : refs(1) {} virtual ~RO() {} '+M+'@ };\n',''),
       'ctorb':('struct RO { u16 size; s16 refs; RO() { refs = 1; } virtual ~RO() {} '+M+'@ };\n',''),
       'pod':('struct RP { u16 size; s16 refs; };\nstruct RO { u16 size; s16 refs; RO() {} virtual ~RO() {} '+M+'@ };\n','refs = 1; ')}
  for a in ('00c91aa8','00c925c4'):
    it=[]
    for (rn,(ro,pre)),nw,(ri,rr) in itertools.product(ROS.items(),NW,enumerate(RR)):
      call='' if ri==2 else 'fn_00cb9cb8(&h); '
      hh='HX' 
      for oi,o in enumerate(('struct O : RO { int mode; int n; RR h; Cs l; O(int m) : l(4000) { '+pre+'mode = m; '+call+'n = 0; } virtual ~O(); };\n',
               'struct O : RO { int mode; int n; RR h; Cs l; O(int m) : mode(m), l(4000) { '+pre+call+'n = 0; } virtual ~O(); };\n',
               'struct Oh : RO { int mode; int n; };\nstruct O : Oh { RR h; Cs l; O(int m) : l(4000) { '+pre+'mode = m; '+call+'n = 0; } virtual ~O(); };\n')):
        if a=='00c91aa8': b='extern "C" O* fn_00c91aa8() { return new O(1); }\n'
        else: b='extern O* G;\nextern "C" void fn_00c925c4(int m) { if (G) G->mode = m; else { O* o = new O(1); o->mode = m; if (G) G->rem(); G = o; } }\n'
        it.append((f'{rn}{nw==NW[0]}{ri}{oi}',L+TL+AL+CSX+ro.replace('@',nw)+rr+o+b+A%(a,a)))
    r=sweep(a,it,5); show(a,r[0][2],24)
