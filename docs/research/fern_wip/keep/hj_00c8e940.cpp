typedef unsigned int u32;
struct RO { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual ~RO(); u32 z; int m_8; void ad() { m_8++; } void rr() { m_8--; if (m_8 == 0) delete this; } };
extern __thread RO* inst __asm__("hkThreadMemory__s_threadMemoryInstance");
void f(RO* p) { if (p) p->m_8++; RO* o = inst; if (o && --o->m_8 == 0) delete o; inst = p; }
// as ._Z1fP2RO 00c8e940
