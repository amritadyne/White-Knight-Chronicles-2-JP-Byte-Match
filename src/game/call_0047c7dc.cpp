#include "wkc2.h"
struct T; extern "C" { void* fn_0037a3c4(T*, int); int fn_00041bd0(void*); } static inline bool ok(T* t) { return t && fn_0037a3c4(t, 1); }
struct C { char p[12]; int f; }; struct N { char p[12]; C* c; u32 x; T* t; inline bool begin() { T* q = t; c->f = 0; if (!q) return false; return fn_0037a3c4(q, 1); } inline bool ready() { if (!t) return false; return fn_0037a3c4(t, 1); } }; extern N* gg; static inline int run(N* m, void* a);
extern N* M; static inline int run(N* m, void* a) { if (!m->c) return 0; T* t = m->t; m->c->f = 0; if (!t) return 0; if (!fn_0037a3c4(t, 1)) return 0; int v = fn_00041bd0(a); M->c->f = v; return 1; } static inline bool put(void* a) { int v = fn_00041bd0(a); M->c->f = v; return true; }
extern "C" bool fn_0047c7dc(void* a) { if (!M->c) return 0; T* t = M->t; M->c->f = 0; if (!t) return 0; if (!fn_0037a3c4(t, 1)) return 0; int v = fn_00041bd0(a); M->c->f = v; return 1; }
