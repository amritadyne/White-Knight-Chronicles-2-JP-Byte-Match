typedef unsigned int u32;
struct Ag { u32 z[2]; void* m_8; }; struct Ce { Ag* a; void* e; };
template <class T> struct Ar { T* d; int n; int c; T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } };
struct Co { u32 z[4]; }; struct En { Co c; Co col; u32 y[16]; Ar<Ce> ce;  };
static inline Ce* fi(Ar<Ce>& a, void* p) { return 0; for (int i = 0; i < a.n; i++) { Ce e = a[i]; if (e.e == p) return &e; } }
static inline Ce* fj(Ar<Ce>& a, void* p) { Ce* e = a.d; for (int i = a.n - 1; 0 <= i; i--, e++) { if (e->e == p) return e; } return 0; }
void* f(En* t, En* o) { Ce* e = fi(t->ce, &o->col); if (e) return e->a->m_8; return 0; }
// as ._Z1fP2EnS0_ 00df2bd8
