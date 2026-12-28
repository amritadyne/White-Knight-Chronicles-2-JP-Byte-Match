from hv1 import *; from cds import *; import itertools
t=H()+'''
#undef TM
struct Rw { void* h; int n; };
struct TN { u32 p[9]; int m_24; Rw m_28[40]; void put(int r, void* p, int c) __asm__("fn_00c8e590"); void de(void* p, int n, int cls) __asm__("fn_00c8f930");
  void fr(int r, void* p, int c) { Rw& w = m_28[r]; if (w.n >= m_24) { put(r, p, c); return; } w.n++; *(void**)p = w.h; w.h = p; } };
extern __thread TN* TT __asm__("hkThreadMemory__s_threadMemoryInstance");
#define TM TT
struct Ct { u32 a[8]; void operator delete(void* p) { TT->fr(11, p, 32); } };
struct T { Ar<Ct*> m_0; Ar<T*> m_c; ~T(); void operator delete(void* p) { TT->fr(2, p, 13); } };
T::~T() { if ((m_0.c & 0x40000000) == 0) { for (int i = 0; i < m_0.n; i++) delete m_0[i]; for (int i = 0; i < m_c.n; i++) delete m_c[i]; } }
// as ._ZN1TD1Ev 00f38c28
'''
if __name__=='__main__': go('00f38c28',t,w=190,m=60)
