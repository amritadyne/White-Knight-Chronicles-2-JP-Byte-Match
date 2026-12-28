#include "wkc2.h"
extern "C" void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc80a0");
#define fn_00bc80a0(a, b, c) memset((void*)(a), (int)(b), (__SIZE_TYPE__)(c))
extern "C" void fn_00bc8a30(void*, int); struct K { u32 a, b, c; K(int k) { fn_00bc8a30(this, k); } }; struct E { u32 a, b, c; }; struct O { char p[272]; E* e; char q[4156]; u32 n; }; struct G { u32 z; O* o; }; extern "C" { extern G g_008ae76c_0; extern int g_008ae76c_1[]; u32 fn_00bc9020(); E* fn_00bc9490(K, u32, int);   }
extern "C" {
extern "C" int fn_008ae76c() { g_008ae76c_0.o->n = fn_00bc9020(); g_008ae76c_0.o->e = fn_00bc9490(K(g_008ae76c_1[42]), g_008ae76c_0.o->n * sizeof(E), 0); fn_00bc80a0((int)(g_008ae76c_0.o->e), 0, g_008ae76c_0.o->n * sizeof(E)); return 0; }
}
