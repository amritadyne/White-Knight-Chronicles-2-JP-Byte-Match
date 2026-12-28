// flags: -O2
// flags: -O2
#include "wkc2.h"
struct Pk { u32 a, b; u16 c, d; }; struct Rb { u32 b; u32 cu; }; struct Cm { char z[12]; u32 m_12; int y; u32 m_20; u8 m_24; }; struct Ds { int m_0; int m_4; }; struct __attribute__((may_alias)) Cd { u16 a, b; int c; }; struct Ct { Cm* m_0; }; struct __attribute__((may_alias)) Sq { u16 op, z; u16 c, d; u32 a, b; };
extern "C" { void* fn_00b5c824(u32, Ds*); void* fn_00b5ccec(u32, Ds*); void fn_00b5ccb4(u32, Ds*, Pk*); void* fn_00c62684(void*, u32); void fn_00b5d9c0(void*, void*); void fn_00b5c788(void*, void*); }
static inline void hd(Cd* c, int a, int b, int d) { c->a = a; c->b = b; c->c = d; }
static inline void put(volatile Sq* q, u16 d, u16 c, u16 a, u32 b) { q->d = d; q->b = b; q->c = c; q->a = a; }
void f(Ct* t, u32 x, Ds* o) { if (o->m_4) { Pk k; fn_00b5ccb4(x, o, &k); volatile Sq* q = (volatile Sq*)fn_00c62684(t, 16); put(q, k.d, k.c, k.a, k.b); Cm* m = t->m_0; q->z = 0; q->op = 2; m->m_24 = 0; m->m_12 = m->m_20 + 16; }   void* a = fn_00b5c824(x, o); void* b = fn_00b5ccec(x, o); if (a && b) { char* s = (char*)fn_00c62684(t, 64); volatile Cd* c = (volatile Cd*)s; c->b = 16; c->a = 16; c->c = 0; fn_00b5d9c0((void*)a, s + 16); c = (volatile Cd*)(s + 32); c->a = 18; c->b = 16; c->c = 0; fn_00b5c788((void*)b, s + 48); Cm* m = t->m_0; m->m_12 = m->m_20 + 64; m->m_24 = 0; } }
// as ._Z1fP2CtjP2Ds 00b02e4c
