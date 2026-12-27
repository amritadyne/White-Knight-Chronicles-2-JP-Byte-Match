#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" struct Fl { char c[528]; }; struct A { int a; const char* p; }; struct Q { char p[248]; void* t; }; struct M { int a, b; Q* q; }; struct G { char p[108]; M* m; }; extern G* g_006bd00c_0; extern const char g_006bd00c_1[]; extern "C" { A* fn_0045c230(void*); void fn_0003dd04(Fl*); bool fn_0003f364(Fl*, const char*, const char*); bool fn_0003dda0(Fl*, int); } static inline bool ld(A* a) { if (!a->p) return true; Fl f; fn_0003dd04(&f); bool ok = fn_0003f364(&f, a->p, g_006bd00c_1); if (!fn_0003dda0(&f, 0) || !ok) return false; return true; } extern "C" bool fn_006bd00c() { A* a = fn_0045c230(g_006bd00c_0->m->q->t); if (!a || !ld(a)) return false; return true; }
