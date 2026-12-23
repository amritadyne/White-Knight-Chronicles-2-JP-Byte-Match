from dt100 import *
from dt103 import L,sub,O
if __name__=='__main__':
  flags(HK)
  a='00c922e8'; it=[]
  RC='struct R { virtual void z(); virtual void del(); u16 size; s16 refs; };\n'
  for rt in ('s16','u16'):
   for bi,b in enumerate(('if (r->size == 0) return; if (r->refs == 1) { r->refs = 0; r->del(); return; } O* o = G; if (o->mode == 1 && V != K) { o->in(); r->refs--; o->out(); } else r->refs--;','if (r->size) { if (r->refs == 1) { r->refs = 0; r->del(); } else { O* o = G; if (o->mode == 1 && V != K) { o->in(); r->refs--; o->out(); } else r->refs--; } }','if (r->size) { if (r->refs != 1) { O* o = G; if (o->mode == 1 && V != K) { o->in(); r->refs--; o->out(); } else r->refs--; } else { r->refs = 0; r->del(); } }')):
      it.append((f'{rt}{bi}',L+O+RC.replace('s16 refs',rt+' refs')+'extern "C" void fn_'+a+'(R* r) { '+sub(b)+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
