#include "wkc2.h"
struct E { char p[144]; u8 a : 5; bool f : 1; u8 b : 2; char q[183]; }; struct T { u16 n; u16 y; int z; E e[16]; E* get() { if (n == 16) return 0; E* p = e; for (int i = 0; i < 16; i++, p++) if (!p->f) { n++; p->f = 1; return p; } return 0; } };
extern "C" { T g_014357f0; } 
extern "C" E* fn_00017934() { return g_014357f0.get(); }
