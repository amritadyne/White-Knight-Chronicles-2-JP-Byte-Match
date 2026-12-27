#include "wkc2.h"
struct E { char z[36]; u16 k; char z1[22]; }; static inline bool is(u16 k, E* e) { return (u16)k == e->k; } struct S { void* d; int z; u32 n; E* e; E* find(u16 k) { for (u32 i = 0; i < n; i++) { E* p = &e[i]; if (is(k, p)) return p; } return 0; } }; extern "C" u8 fn_0037a360(void*); 
extern "C" E* fn_00441650(S* s, u16 k) { if (!s->d) return 0; if (!fn_0037a360(s->d)) return 0; E* e = s->e; u32 n = s->n; for (u32 i = 0; i < n; i++, e++) { if (is(k, e)) return e; } return 0; }
