#include "wkc2.h"
extern "C" struct Q { u64 a[6]; }; struct Qa { u64 a[4]; }; struct S { char p[23592]; Q q; }; static inline void cp(Q* d, const Q* s) { *d = *s; } extern "C" { void fn_0001cf80(S* s, const Q* q) { u64* d = ((S*)s)->q.a; const u64* p = q->a; u64 a = p[0], b = p[1], c = p[2], e = p[3]; d[0] = a; d[1] = b; d[2] = c; d[3] = e; a = p[5]; b = p[4]; d[5] = a; d[4] = b; } }
