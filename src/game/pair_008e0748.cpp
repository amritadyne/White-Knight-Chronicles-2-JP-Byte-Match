#include "wkc2.h"
extern "C" void fn_008ea094(void*, const void*); struct T { int z[1032]; }; static inline void call(void* p, const T& t) { if (p) fn_008ea094(p, &t); } static inline void call(void* p, const T* t) { if (p) fn_008ea094(p, t); } struct G { void* a; }; struct S { char q[272]; T t; void* p; void go(const T* t) { if (p) fn_008ea094(p, t); } };
extern G* g_014fae3c; extern "C" void* fn_00bc8250(void*); extern "C" u8 fn_00bc8430(void*); 
extern "C" void fn_008e0748(S* s) { void* r = fn_00bc8250(g_014fae3c->a); if (!(!r || fn_00bc8430(r))) return; call(s->p, &s->t); }
