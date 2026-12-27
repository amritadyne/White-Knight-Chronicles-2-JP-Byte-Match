#include "wkc2.h"
struct H { int a; void* p; }; struct E { u16 a, k; int b, c; }; struct T { u8 z[20]; }; extern "C" { u32 fn_005afc18(void*); E* fn_005b0260(void*); u32 fn_005afbf8(void*); T* fn_005afe74(void*);
extern "C" T* fn_0055f848(void* s, H* h, u32 i) { if (!h || !h->p) return 0; if (i >= fn_005afc18(h->p)) return 0; E* e = &fn_005b0260(h->p)[i]; if (fn_005afbf8(h->p) <= e->k) return 0; return &fn_005afe74(h->p)[e->k]; } }
