#include "wkc2.h"
#include "wkc2_vmath.h"
struct Fl { char c[528]; }; struct A { int a; const char* p; }; extern "C" { void fn_0003dd04(Fl*); bool fn_0003f364(Fl*, const char*, const char*); bool fn_0003dda0(Fl*, int); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" const char g_01429064[];
extern "C" bool fn_0046c508(A* a) { if (!a->p) return true; Fl f; fn_0003dd04(&f); bool ok = fn_0003f364(&f, a->p, g_01429064); if (!fn_0003dda0(&f, 0) || !ok) return false; return true; }
extern "C" bool fn_0046c5c8(A* a) { if (!a->p) return true; Fl f; fn_0003dd04(&f); bool ok = fn_0003f364(&f, a->p, g_01429064); if (!fn_0003dda0(&f, 0) || !ok) return false; return true; }
