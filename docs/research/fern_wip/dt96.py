from dt75 import *
L='#include "wkc2_lock.h"\n'
TL='struct tlsr { void* f_0; };\nextern __thread tlsr tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));\nextern __thread int tls_00c924ac_0 __attribute__((tls_model("local-exec")));\n'
def OO(x,y): return 'struct O { int z[2]; int mode; int n; int y[2]; HkLock l; void in() { '+x+' } void out() { '+y+' } };\nextern O* G;\n'
INs=['if (V != K) { l.lock(); n = 1; V = K; } else n++;','if (V == K) { n++; return; } HkLock* p = &l; p->lock(); n = 1; V = K;','if (V == K) n++; else { HkLock* p = &l; p->lock(); n = 1; V = K; }','if (V == K) { n++; } else { HkLock* p = &l; p->lock(); V = K; n = 1; }','if (V != K) { HkLock* p = &l; p->lock(); n = 1; V = K; } else n++;','if (V != K) { l.enter(fn_00cb70b0()); n = 1; V = K; } else ++n;']
OUTs=['if (--n <= 0) { V = 0; l.unlock(); }','n--; if (n <= 0) { V = 0; HkLock* p = &l; p->unlock(); }']
if __name__=='__main__':
  sub=0; a="00c924ac"; it=[]
  sub=lambda s:s.replace('K','0x23DF4554').replace('V','tls_00c924ac_0')
  for i,x in enumerate(INs):
   for w in ('G->in();','O* o = G; o->in();'):
    it.append((f'{i}{w}',L+TL+OO(sub(x),'')+'extern "C" void fn_00c924ac() { '+w+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
  RC='struct R { virtual ~R(); u16 size; s16 refs; };\n'
  a='00c91ca4'; it=[]
  for rt in ('u16','s16'):
   for i,x in enumerate(INs):
    for j,y in enumerate(OUTs):
     for b in ('if (r->size == 0) return; O* o = G; if (o->mode == 1 && V != K) { o->in(); r->refs++; o->out(); } else r->refs++;','if (r->size == 0) return; O* o = G; if (o->mode == 1) { if (V != K) { o->in(); r->refs++; o->out(); return; } } r->refs++;'):
      it.append((f'{rt}{i}{j}{b[40:70]}',L+TL+OO(sub(x),sub(y))+RC.replace('s16 refs',rt+' refs')+'extern "C" void fn_00c91ca4(R* r) { '+sub(b).replace('=> ','')+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],60)
