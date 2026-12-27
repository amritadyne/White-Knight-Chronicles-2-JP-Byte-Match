#include "wkc2.h"
#include "wkc2_vmath.h"

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct E { int id; char p[100]; }; struct T { char p[108]; struct Su { u32 n[18]; E* e[18]; } u; E* find(int i, int k) const { E* r = u.e[i]; for (int j = 0; j < u.n[i]; j++, r++) if (r->id == k) return r; return 0; } };
extern "C" char* fn_0046f528(T* t, int k, int c) { if (c < 0) return 0; u32 i = 0, m = 18; if (c < 18) { m = c + 1; i = c; } for (; i < m; i++) { E* r = t->find(i, k); if (r) return (char*)r; } return 0; }
