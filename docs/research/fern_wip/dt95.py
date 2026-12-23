from dt75 import *
L='#include "wkc2_lock.h"\n'
TL='struct tlsr { void* f_0; };\nextern __thread tlsr tls_00bdd1b0_0;\nextern __thread int tls_00c924ac_0;\n'
if __name__=='__main__':
  a='00cab518'; it=[]
  DI='u64 id = fn_00cb70b0(); if (X->owner == id) X->depth++; else { fn_0105af08(X->mutex, 0); while (fn_01057a88(X)) lock_sleep(1); X->owner = id; X->depth = 1; }'
  for k,(d,b) in enumerate((('',DI.replace('X','t')+' return t->w;'),('static inline void lk(HkLock* l) { '+DI.replace('X','l')+' }\n','lk(t); return t->w;'),('static inline void lk(HkLock* l) { l->lock(); }\n','lk(t); return t->w;'),('struct Q2 : HkLock { void en() { lock(); } };\n','((Q2*)t)->en(); return t->w;'),('struct Q2 : LockBase { void en() { enter(fn_00cb70b0()); } };\n','((Q2*)t)->en(); return t->w;'),('','t->enter(fn_00cb70b0()); return t->w;'),('','HkLock* l = t; l->lock(); return t->w;'),('struct Q2 : LockBase { void en() { '+DI.replace('X','this')+' } };\n','((Q2*)t)->en(); return t->w;'))):
   it.append((str(k),L+d+'struct T : HkLock { int w; };\nextern "C" int fn_00cab518(T* t) { '+b+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
  O='struct O { int z[2]; int mode; int n; int y[2]; HkLock l; void in() { if (tls_00c924ac_0 != 0x23DF4554) { l.lock(); n = 1; tls_00c924ac_0 = 0x23DF4554; } else n++; } void out() { if (--n <= 0) { tls_00c924ac_0 = 0; l.unlock(); } } };\nextern O* G;\n'
  a='00c924ac'; it=[]
  for w in ('O* o = G; if (V != 0x23DF4554) { o->l.lock(); o->n = 1; V = 0x23DF4554; } else o->n++;','O* o = G; if (V == 0x23DF4554) o->n++; else { o->l.lock(); o->n = 1; V = 0x23DF4554; }','G->in();','O* o = G; if (V != 0x23DF4554) { o->l.lock(); V = 0x23DF4554; o->n = 1; } else ++o->n;'):
   it.append((w[:20],L+TL+O+'extern "C" void fn_00c924ac() { '+w.replace('V','tls_00c924ac_0')+' }\n'+A%(a,a)))
  r=sweep(a,it,2); show(a,r[0][2],40)
  RC='struct R { virtual ~R(); u16 size; s16 refs; };\n'
  a='00c91ca4'; it=[]
  for rt in ('u16','s16'):
   for b in ('if (r->size == 0) return; O* o = G; if (o->mode == 1) { if (V == 0x23DF4554) r->refs++; else { o->in(); r->refs++; o->out(); } } else r->refs++;','if (r->size == 0) return; O* o = G; if (o->mode == 1 && V != 0x23DF4554) { o->in(); r->refs++; o->out(); } else r->refs++;','if (r->size) { O* o = G; if (o->mode != 1 || V == 0x23DF4554) { r->refs++; return; } o->in(); r->refs++; o->out(); }','if (r->size == 0) return; O* o = G; if (o->mode == 1 && V != 0x23DF4554) { o->l.lock(); o->n = 1; V = 0x23DF4554; r->refs++; o->out(); } else r->refs++;'):
    it.append((rt+b[30:60],L+TL+O+RC.replace('s16 refs',rt+' refs')+'extern "C" void fn_00c91ca4(R* r) { '+b.replace('V','tls_00c924ac_0')+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],60)
  a='00cba1e8'; it=[]
  for b in ('int id = (int)fn_00cb70b0(); r->n++; r->k = (r->k << 1) | 1; if (r->a == -15) r->a = id;','int id = (int)fn_00cb70b0(); r->k = (r->k << 1) | 1; r->n++; if (r->a == -15) r->a = id;'):
   for h in ('s16 n; u16 k','u16 n; u16 k','s16 n; s16 k'):
    it.append((b[30:50]+h,L+'struct R { int a; '+h+'; };\nextern HkLock* G;\nextern "C" void fn_'+a+'(R* r) { if (r->a != -47) { HkLock* l = G; l->lock(); '+b+' l->unlock(); } }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
  a='00cba620'; it=[]
  for b in ('int f = 1; if (r->a != -47) { HkLock* l = G; l->lock(); f = r->a == (int)fn_00cb70b0(); l->unlock(); } return f;','bool f = true; if (r->a != -47) { HkLock* l = G; l->lock(); f = r->a == (int)fn_00cb70b0(); l->unlock(); } return f;'):
    it.append((b[:20],L+'struct R { int a; s16 n; u16 k; };\nextern HkLock* G;\nextern "C" int fn_'+a+'(R* r) { '+b+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
