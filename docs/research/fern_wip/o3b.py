from dt75 import *
W='#include "wkc2.h"\n'
AR='template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };\n'
def go(a,it,n=3,k=30): r=sweep(a,it,n); show(a,r[0][2],k)
if __name__=='__main__':
  flags(HK)
  TL='struct tlsr { void* f_0; };\nextern __thread tlsr tls_00bdd1b0_0;\nextern "C" { void fn_00c8f930(void*, void*, int, int); void fn_00c922e8(void*); }\n'
  for a in ('00f3a550','00f3a380'):
   it=[]
   for k,l in enumerate(('int k = n; for (int i = 0; i < k; i++) d[i].~T();','for (int i = 0; i < n; i++) d[i].~T();')):
    for m in (0,1):
     it.append((f'{k}{m}',W+TL+'template <class T> struct Ar { T* d; int n; int cap; ~Ar() { '+l+' if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); } };\nstruct E { void* p; int z[19]; ~E() { fn_00c922e8(p); } };\nstruct B { virtual ~B() {} int z; };\n'+('struct M : B { virtual ~M() {} };\n' if m else '')+'struct T : '+('M' if m else 'B')+' { Ar<E> a; virtual ~T(); };\nT::~T() {}\n// as ._ZN1TD1Ev '+a+'\n'))
   go(a,it)
  a='00f9d520'; it=[]
  for k,b in enumerate(('int k = 1; for (int i = 0; i < n; i++) if (t->a[i] != t->a[i + 1]) k++; return k;','int k = 0; for (int i = 0; i < n; i++) if (t->a[i + 1] != t->a[i]) k++; return k + 1;','int k = 0; float* a = t->a; for (int i = 0; i < n; i++) { if (a[i + 1] != a[i]) k++; } return k + 1;')):
   it.append((str(k),W+'struct T { float* a; };\nextern "C" int fn_'+a+'(T* t, int n) { '+b+' }\n'+A%(a,a)))
  go(a,it)
  a='00ced938'; it=[]
  for k,b in enumerate(('char* s = b + *p; int n = 0; while (s[n]) n++; n++; while (n & 3) n++; *p += n;','char* s = b + *p; int n = 0; while (s[n] != 0) n++; n++; while (n % 4) n++; *p += n;','char* s = b + *p; int n; for (n = 0; s[n]; n++) ; n++; for (; n & 3; n++) ; *p = *p + n;')):
   it.append((str(k),W+'extern "C" void fn_'+a+'(char* b, int* p) { '+b+' }\n'+A%(a,a)))
  go(a,it)
  V='typedef __vector float vf;\nstruct S { int z; u8 on; };\nstruct X3 { vf v[3]; };\nstruct T { int z[3]; S** a; int n; X3* x; };\n'
  a='00f7c3c0'; it=[]
  for k,b in enumerate(('for (int i = 0; i < t->n; i++) if (t->a[i]->on) o[i].v[0] = x[i].v[0];','for (int i = 0; i < t->n; i++) { S* s = t->a[i]; vf* p = &x[i].v[0]; vf* q = &o[i].v[0]; if (s->on) *q = *p; }','for (int i = 0; i < t->n; i++) { X3& p = x[i]; X3& q = o[i]; if (t->a[i]->on) q.v[0] = p.v[0]; }')):
   it.append((str(k),W+V+'extern "C" void fn_'+a+'(T* t, X3* x, X3* o) { '+b+' }\n'+A%(a,a)))
  go(a,it)
  a='00f7c670'; it=[]
  for k,b in enumerate(('for (int i = 0; i < t->n; i++) if (t->a[i]->on) o[i].v[0] = t->x[i].v[0];','for (int i = 0; i < t->n; i++) { X3& q = o[i]; if (t->a[i]->on) q.v[0] = t->x[i].v[0]; }')):
   it.append((str(k),W+V+'extern "C" void fn_'+a+'(T* t, X3* o) { '+b+' }\n'+A%(a,a)))
  go(a,it)
  a='00f590f0'; it=[]
  VV=''.join(f'virtual void v{i}(); ' for i in range(14))
  for k,b in enumerate(('O* m = 0; int n = t->cnt(); for (int i = 0; i < n; i++) { if (e[i].p) { O* o = e[i].o; if (!m || o->k < m->k) m = o; } } return m;','int n = t->cnt(); O* m = 0; for (int i = 0; i < n; i++) { if (e[i].p) { if (m == 0 || e[i].o->k < m->k) m = e[i].o; } } return m;','int n = t->cnt(); O* m = 0; for (int i = 0; i < n; i++) { E& r = e[i]; if (r.p == 0) continue; if (m == 0 || r.o->k < m->k) m = r.o; } return m;')):
   it.append((str(k),W+'struct O { int z[7]; float k; };\nstruct E { int z[12]; O* o; int y; void* p; int x[5]; };\nstruct T { '+VV+'virtual int cnt(); };\nextern "C" O* fn_'+a+'(T* t, int, E* e) { '+b+' }\n'+A%(a,a)))
  go(a,it)
  a='00f58ec0'; it=[]
  for k,b in enumerate(('int s = 0; int n = t->n; for (u8 i = 0; i < n; i++) s += t->cnt(i); return s;','int s = 0; for (u8 i = 0; i < t->n; i++) s += t->cnt(i); return s;')):
   it.append((str(k),W+'struct T { '+VV+'virtual int cnt(u8); int z[4]; int n; };\nextern "C" int fn_'+a+'(T* t) { '+b+' }\n'+A%(a,a)))
  go(a,it)
  a='00fdc618'; it=[]
  for k,b in enumerate(('for (int i = 0; i < n; i++) t->m[p[i].a->t][p[i].b->t]->go(p[i]);','for (int i = 0; i < n; i++) { int a = p[i].a->t; int b = p[i].b->t; V* v = t->m[a][b]; v->go(p[i]); }')):
   it.append((str(k),W+'struct C { int z; s8 t; };\nstruct P { C* a; C* b; };\nstruct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void go(P&); };\nstruct T { V* m[8][8]; };\nextern "C" void fn_'+a+'(T* t, P* p, int n) { '+b+' }\n'+A%(a,a)))
  go(a,it)
