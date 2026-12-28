#include "wkc2.h"
extern "C" typedef vector float vf; struct S { char p[16]; u32 a; }; extern "C" { void fn_00bcbec0(void*, u32); float fn_00936f8c(S* s) { vf v; fn_00bcbec0(&v, s->a); return vec_extract(v, 1); } }
