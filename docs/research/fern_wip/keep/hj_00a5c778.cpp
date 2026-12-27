#include "wkc2.h"
struct Ev { int m_0, m_4; const char* m_8; }; struct Sl { int z[6]; void (*m_24)(int, Ev*, void*); struct { char b[28]; } m_28; int m_56, m_60; char y[32]; }; struct Vu { int z[8]; void (*m_32)(Sl*, Ev*); }; extern "C" { extern const Vu g_0135441c_; }
extern "C" void* memset(void*, int, unsigned int);
void f(Sl* p) { if (!p) return; Ev e; e.m_0 = 200; e.m_4 = 0; e.m_8 = "Subscription Aborted"; for (u32 i = 0; i != 32; i++) { Sl* s = &p[i]; g_0135441c_.m_32(s, &e); if (s->m_24) { s->m_56 = -937; s->m_60 = 1; s->m_24(0, &e, &s->m_28); } memset(s, 0, 96); } }
// as ._Z1fP2Sl 00a5c778
