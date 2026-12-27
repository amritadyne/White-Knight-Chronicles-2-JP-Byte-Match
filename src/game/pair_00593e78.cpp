#include "wkc2.h"
struct T { u16 a, b; u8 c, d, e, f; T& operator=(const T& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; f = o.f; return *this; } };
static inline u16 sw(u16 x) { return (x << 8) | (x >> 8); }
extern "C" void fn_00593e78(T* o, const T* p) { o->a = sw(p->a); o->b = sw(p->b); o->c = p->c; o->d = p->d; o->e = p->e; o->f = p->f; }
