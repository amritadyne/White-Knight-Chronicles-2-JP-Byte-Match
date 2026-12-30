#include "wkc2.h"
extern "C" int fn_00cd9adc(int n);
struct K;
struct Co { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void ob(const char* n, const void* p, const K* k = 0); virtual void v5(); virtual void ck(int f, const char* n, const void* p, int u, int a); virtual void bg(const char* n); virtual void en(); int z; const void* w;
  void df(const char* n, const void* p, int s, int f = 0) __asm__("fn_00cd9fa0"); };
template<class T> struct Ar { T* d; int n; int c; int cp() const { return c & 0x3fffffff; } };
struct S20 { u32 a[5]; }; struct S16 { u32 a[4]; }; struct Ob {};
struct Pg { Ar<S20>* o; u32 b; Pg* nx; };
struct Pq { u32 a, b, c; };
struct Oq { Ar<S20> a; u32 z; Ar<S20> b; Ar<S16> c; };
struct Ci { u8 z[248]; const void* f; };
struct W { u32 vt, r; const void* si; u32 q0[5]; const void* fx; u32 q1; Ar<Ob*> ac, in, di; const void* mm; u32 q2; const void* bp; u32 q3[2]; const void *bd0, *bd1, *bd2, *bd3, *mj; Ci* ci; const void *fi, *di2, *cf; Oq* oq; u32 q4[5]; Pg* pq; u32 q5[5]; const void* c0; u32 q6; const void *c1, *pm; u32 q7[16]; Ar<Ob*> ph; u32 q8[3]; Ar<Ob*> l[11]; u32 q9[3]; const void* bb; };
template<class T> static inline void ay(Co* c, const char* n, const Ar<T>& a) { if (a.c >= 0) { const int k = fn_00cd9adc(a.cp() * sizeof(T)); c->ck(3, n, a.d, a.n * sizeof(T), k); } }
extern "C" void xg(const W* w, Co* c, const K* k);
void xg(const W* w, Co* c, const K* k) {
  c->w = w->ci;
  ay(c, "activeIslands", w->ac); { const Ar<Ob*>& a = w->ac; for (int i = a.n - 1; i >= 0; i--) c->ob("Active", a.d[i]); }
  ay(c, "inactiveIslands", w->in); { const Ar<Ob*>& a = w->in; for (int i = a.n - 1; i >= 0; i--) c->ob("Inactive", a.d[i]); }
  c->ob("Fixed", w->fx);
  ay(c, "PhantomPtrs", w->ph); { const Ar<Ob*>& a = w->ph; for (int i = 0; i < a.n; i++) c->ob("Phantoms", a.d[i]); }
  c->df("modifyConstraintCriticalSection", w->c0, 56); c->df("islandDirtyListCriticalSection", w->c1, 56); c->df("propertyMasterLock", w->pm, 56); c->df("multithreadedSimulationJobData", w->mj, 688);
  for (Pg* p = w->pq; p; p = p->nx) { c->df("pendingOperationQueues", w->pq, 16); if (w->pq->o) ay(c, "pendingOperationQueuesArray", *w->pq->o); }
  c->bg("Internal"); c->ob("Simulation", w->si); ay(c, "DirtyIslPtr", w->di); c->ob("MaintnceMgr", w->mm);
  c->df("OpQueue", w->oq, 40); c->bg("OpQueue"); ay(c, "Operations", w->oq->a); ay(c, "IslandMerges", w->oq->b); ay(c, "BodyOperations", w->oq->c); c->en();
  c->ob("broadPhaseBorder", w->bb);
  c->bg("Collide"); c->ob("Broadphase", w->bp); c->df("BpDispatch", w->bd0, 268); c->df("BpDispatch", w->bd2, 16); c->df("BpDispatch", w->bd1, 12); c->df("BpDispatch", w->bd3, 12);
  c->df("CollInput", w->ci, 256); if (w->ci) c->df("collisionAgentConfig", w->ci->f, 16);
  c->ob("Filter", w->fi); c->ob("convexListFilter", w->cf); c->ob("Dispatcher", w->di2); c->en(); c->en();
  c->bg("Listeners"); ay(c, "EntLisPtr", w->l[0]); ay(c, "PhantLisPtr", w->l[1]); ay(c, "ConstrLisPtr", w->l[2]); ay(c, "WldDelLisPtr", w->l[3]); ay(c, "IslActLisPtr", w->l[4]); ay(c, "PstSimLisPtr", w->l[5]); ay(c, "PstIntLisPtr", w->l[6]); ay(c, "PstColLisPtr", w->l[7]); ay(c, "PstIntLisPtr", w->l[8]); ay(c, "CollLisPtr", w->l[10]); c->en();
  c->w = 0; }
// as .xg 00e08aa8
