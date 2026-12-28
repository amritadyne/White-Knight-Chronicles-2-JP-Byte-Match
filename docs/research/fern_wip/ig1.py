from hv1 import *; from cds import *
t=H()+'''
#undef TM
struct TN { void fst(void* p) __asm__("fn_00c90708"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
#define TM hkThreadMemory__s_threadMemoryInstance
#define TT ((TN*)TM)
struct Ob; struct Ti { const char* a; int b; void (*m_8)(void*); };
struct Pe { void* k; void* v; };
struct Pm { Pe* m_d; int m_n; int m_h; ~Pm() __asm__("fn_00cb8e40"); void clr() __asm__("fn_00cb8300"); int fi() const { int i = 0; for (; i <= m_h; i++) if ((int)m_d[i].k != -1) break; return i; } int nx(int i) const { for (++i; i <= m_h; i++) if ((int)m_d[i].k != -1) break; return i; } bool ok(int i) const { return i <= m_h; } void* gk(int i) const { return m_d[i].k; } void* gv(int i) const { return m_d[i].v; } };
struct Sm { Pe* m_d; int m_n; int m_h; ~Sm() __asm__("fn_01056ae4"); void clr() __asm__("fn_01056b04"); long long g(const void* k, u64 d) const __asm__("fn_01056a54"); int sz() const { return m_n; } };
struct Ch { void* p; int n; int c; }; struct E8 { u32 a, b; };
template <class T> struct Rp { T* p; ~Rp() { if (p) p->remr(); p = 0; } };
struct W : RO { int m_8; void* m_12; Pm m_16; Sm m_28; int m_40; Rp<RO> m_44; int m_48; Ar<void*> m_52; Ar<Ch> m_64; Ar<E8> m_76; Ar<E8> m_88; virtual ~W();
 void f1() { if (m_48 && m_28.sz() > 0) { for (int i = m_16.fi(); m_16.ok(i); i = m_16.nx(i)) { const Ti* t = (const Ti*)(int)m_28.g(m_16.gv(i), 0); if (t && t->m_8) t->m_8(m_16.gk(i)); } } }
 void f2() { m_8 = 0; m_16.clr(); m_28.clr(); TN* const h = TT; for (int i = 0; i < m_52.n; i++) h->fst(m_52[i]); for (int i = 0; i < m_64.n; i++) h->de(m_64[i].p, m_64[i].n, m_64[i].c); } };
W::~W() { f1(); f2(); TT->fst(m_12); }
// as ._ZN1WD1Ev 00d11bc0
'''
if __name__=='__main__': go('00d11bc0',t,w=190,m=60)
