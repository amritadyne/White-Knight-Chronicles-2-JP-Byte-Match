#include "wkc2.h"
extern "C" struct E { char p[128]; u16 h; u8 b; }; struct G { int z; E e[4]; }; extern G g_000f9238_0; extern "C" int fn_000f9238(int i) { return g_000f9238_0.e[i].b ? g_000f9238_0.e[i].h : 0; }
