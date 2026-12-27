#include "wkc2.h"
struct E { char n[368]; }; struct S { E e[16]; E* at(u32 i) { return &e[i]; } u32 a(int i) { return (u32)&e[i]; } }; extern "C" int fn_00bc2fc0(const char*, const char*); 
extern "C" E* fn_00151034(S* s, const char* n) { for (int i = 0; i < 16; i++) { E* e = s->at(i); if (e->n[0] && !fn_00bc2fc0(e->n, n)) return e; } return 0; }
