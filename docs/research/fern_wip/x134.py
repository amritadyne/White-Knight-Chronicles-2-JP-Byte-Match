import sys; exec(open(__import__('os').environ['S']+'/x119.py').read().split('# 00c93590')[0])
# 00c8e940: hkThreadMemory::replaceInstance(ref)
H='struct RO { virtual ~RO(); u32 z; int m_8; %s };\nextern __thread RO* inst __asm__("hkThreadMemory__s_threadMemoryInstance");\n'
V='virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3();'
O=[]
for v in ['struct RO { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual ~RO();','struct RO { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void rl();','struct RO { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual ~RO();','struct RO { virtual void a0(); virtual void a1(); virtual void a2(); virtual ~RO();']:
  de='o->rl()' if 'rl()' in v else 'delete o'
  de2='rl()' if 'rl()' in v else 'delete this'
  h='typedef unsigned int u32;\n'+v+' u32 z; int m_8; void ad() { m_8++; } void rr() { m_8--; if (m_8 == 0) %s; } };\nextern __thread RO* inst __asm__("hkThreadMemory__s_threadMemoryInstance");\n'%de2
  for b in ['if (p) p->m_8++; RO* o = inst; if (o && --o->m_8 == 0) %s; inst = p;'%de,'if (p) p->ad(); if (inst) inst->rr(); inst = p;','if (p) p->ad(); RO* o = inst; if (o) o->rr(); inst = p;','if (p) p->m_8++; if (inst && --inst->m_8 == 0) { RO* o = inst; %s; } inst = p;'%de,'if (p != 0) p->ad(); if (inst != 0) inst->rr(); inst = p;']:
    O.append(h+'void f(RO* p) { %s }\n// as ._Z1fP2RO 00c8e940\n'%b)
    O.append(h.replace(' u32 z; int m_8;',' u32 z; int m_8; static void f(RO* p);')+'void RO::f(RO* p) { %s }\n// as ._ZN2RO1fEPS_ 00c8e940\n'%b)
go('00c8e940',O)
# 00df2bd8: hkpEntity::getContactMgr-like findCollisionEntry
O=[]
H='typedef unsigned int u32;\nstruct Ag { u32 z[2]; void* m_8; }; struct Ce { Ag* a; void* e; };\ntemplate <class T> struct Ar { T* d; int n; int c; T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } };\nstruct Co { u32 z[4]; }; struct En { Co c; Co col; u32 y[16]; Ar<Ce> ce; %s };\nstatic inline Ce* fi(Ar<Ce>& a, void* p) { for (int i = 0; i < a.n; i++) { Ce& e = a[i]; if (e.e == p) return &e; } return 0; }\nstatic inline Ce* fj(Ar<Ce>& a, void* p) { Ce* e = a.d; for (int i = a.n - 1; i >= 0; i--, e++) { if (e->e == p) return e; } return 0; }\n'
for b in ['Ar<Ce>& a = t->ce; for (int i = 0; i < a.n; i++) { Ce& e = a[i]; if (e.e == &o->col) return e.a->m_8; } return 0;','Ar<Ce>& a = t->ce; void* p = &o->col; for (int i = 0; i < a.n; i++) { if (a[i].e == p) return a[i].a->m_8; } return 0;','Ar<Ce>& a = t->ce; void* p = &o->col; const int n = a.n; for (int i = 0; i < n; i++) { Ce& e = a[i]; if (e.e == p) return e.a->m_8; } return 0;','Ce* e = fi(t->ce, &o->col); if (e) return e->a->m_8; return 0;','Ce* e = fi(t->ce, &o->col); return e ? e->a->m_8 : 0;','Ce* e = fj(t->ce, &o->col); return e ? e->a->m_8 : 0;','Ar<Ce>& a = t->ce; void* p = &o->col; Ce* e = a.d; for (int i = a.n; i > 0; i--, e++) { if (e->e == p) return e->a->m_8; } return 0;','Ar<Ce>& a = t->ce; void* p = &o->col; Ce* e = a.d; for (int i = 0; i < a.n; i++, e++) { if (e->e == p) return e->a->m_8; } return 0;']:
    O.append(H%''+'void* f(En* t, En* o) { %s }\n// as ._Z1fP2EnS0_ 00df2bd8\n'%b)
go('00df2bd8',O)
