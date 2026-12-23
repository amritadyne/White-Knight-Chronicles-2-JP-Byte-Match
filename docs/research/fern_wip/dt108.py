from dt100 import *
from dt103 import L
import itertools
if __name__=='__main__':
  flags(HK)
  a='00e88398'; t=open(os.environ['S']+'/hkok/00e87ed8.cpp').read().replace('00e87ed8',a); sweep(a,[('p',t)],1)
  a='00cb9e28'; it=[]
  for ty in ('int','u32'):
   for ci,c in enumerate(('switch (r->a) { case C-47: return; case C-63: case C-31: case C-15: G->lock(); r->a = m == 1 ? -31 : -63; break; default: G->lock(); break; }','switch (r->a) { case C-47: return; default: G->lock(); break; case C-63: case C-31: case C-15: G->lock(); r->a = m == 1 ? -31 : -63; break; }','switch (r->a) { case C-47: return; case C-63: case C-31: case C-15: G->lock(); if (m == 1) r->a = -31; else r->a = -63; break; default: G->lock(); break; }')):
    for b in ('r->k <<= 1; r->n++;','r->n++; r->k <<= 1;'):
     it.append((ty+str(ci)+b,L+'struct R { '+ty+' a; s16 n; u16 k; };\nextern HkLock* G;\nextern "C" void fn_'+a+'(R* r, int m) { '+c.replace('C-','(u32)-' if ty=='u32' else '-')+' '+b+' G->unlock(); }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
  Q='struct Q { int w[9]; int f36; int f40; u16 h[8]; int y[7]; struct E { int w; int z[4]; } e[20]; };\nstruct T : HkLock { Q* q; int z60, z64; int n; int y72[19]; void* a[13]; int n200; int y204[78]; s8 cur; char z517[147]; int id[20]; };\nextern "C" void fn_00cb67b8(void*, int);\n'
  SG=[('m','t->lock(); @ t->unlock();'),('g','Guard<HkLock> g(t); @'),('p','struct LL { HkLock* t; LL(HkLock* x) : t(x) { t->lock(); } ~LL() { t->unlock(); } } g(t); @')]
  a='00cabb30'; it=[]
  for sn,sg in SG:
   for bi,b in enumerate(('Q* q = t->q; q->f40 = v; if (v == 0) { for (int i = 0; i < t->n200; i++) { int c = q->h[i]; q->h[i] = 0; for (int j = 0; j < c; j++) fn_00cb67b8(t->a[i], 1); } }','Q* q = t->q; q->f40 = v; if (v == 0) { for (int i = 0; i < t->n200; i++) { int c = q->h[i]; q->h[i] = 0; while (c > 0) { c--; fn_00cb67b8(t->a[i], 1); } } }','Q* q = t->q; q->f40 = v; if (v == 0) { for (int i = 0; i < t->n200; i++) { int c = q->h[i]; q->h[i] = 0; while (c-- > 0) { fn_00cb67b8(t->a[i], 1); } } }')):
    it.append((sn+str(bi),L+Q+'extern "C" void fn_'+a+'(T* t, int v) { '+sg.replace('@',b)+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
  a='00cab998'; it=[]
  for sn,sg in SG:
   for bi,b in enumerate(('t->q->f36 = v; if (t->q->h[t->cur] != 0) { t->q->h[t->cur]--; fn_00cb67b8(t->a[t->cur], 1); }','Q* q = t->q; q->f36 = v; if (q->h[t->cur] != 0) { q->h[t->cur]--; fn_00cb67b8(t->a[t->cur], 1); }','Q* q = t->q; q->f36 = v; u16& c = q->h[t->cur]; if (c != 0) { c--; fn_00cb67b8(t->a[t->cur], 1); }')):
    it.append((sn+str(bi),L+Q+'extern "C" void fn_'+a+'(T* t, int v) { '+sg.replace('@',b)+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
  a='00cabcd0'; it=[]
  for bi,b in enumerate(('t->lock(); int n = t->n; Q* q = t->q; int i; for (i = 0; i < n; i++) if (q->e[i].w) goto f; for (i = 0; i < n; i++) if (t->id[i] != -1) goto f; return 0; f: t->unlock(); return t->id[i];','t->lock(); Q* q = t->q; for (int i = 0; i < t->n; i++) if (q->e[i].w) { t->unlock(); return t->id[i]; } for (int i = 0; i < t->n; i++) if (t->id[i] != -1) { t->unlock(); return t->id[i]; } return 0;')):
    for rt in ('int','u32'):
     it.append((rt+str(bi),L+Q+'extern "C" '+rt+' fn_'+a+'(T* t) { '+b+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
  a='00e3fa78'; it=[]
  Z='extern "C" void fn_00c86620(void*, int);\nstruct E { int z[8]; s16 y; u16 idx; u32 a : 18; u32 b : 2; u32 c : 12; };\nstruct Ar { E** d; int n; int cap; void push(E* e) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, 4); d[n++] = e; } void push2(E* e) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, 4); d[n] = e; n++; } };\nstruct T { int w[16]; Ar ar; int y[28]; HkLock* l; };\n'
  for p in ('push','push2'):
   for bi,b in enumerate(('e->b = 0; t->l->lock(); if (e->idx == 0xffff) { e->idx = t->ar.n; t->ar.P(e); } t->l->unlock();','e->b = 0; t->l->lock(); if (e->idx == 0xffff) { Ar& r = t->ar; e->idx = r.n; r.P(e); } t->l->unlock();')):
    it.append((p+str(bi),L+Z+'extern "C" void fn_'+a+'(T* t, E* e) { '+b.replace('P(',p+'(')+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
