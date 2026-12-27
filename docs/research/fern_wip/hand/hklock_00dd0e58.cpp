// Statement order and structure after fnv_decomp (https://github.com/momusdigital/fnv_decomp, CC0), a decompilation that contains Havok.
// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dd0e58 { char m_bool; hkBool_00dd0e58() {} hkBool_00dd0e58(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dd0e58 { int m_finishing; };
struct hkThreadMemory_00dd0e58 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dd0e58* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dd0e58 { hkBaseObject_00dd0e58() { }  hkBaseObject_00dd0e58(int) {} virtual ~hkBaseObject_00dd0e58() {} virtual void __first_virtual(); };
struct hkReferencedObject_00dd0e58 : hkBaseObject_00dd0e58 {
    u16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00dd0e58() { m_referenceCount = 1; } hkReferencedObject_00dd0e58(const hkReferencedObject_00dd0e58&) { m_referenceCount = 1; }
    hkReferencedObject_00dd0e58(hkFinishLoadedObjectFlag_00dd0e58) {}
    virtual ~hkReferencedObject_00dd0e58() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dd0e58* b = static_cast<hkReferencedObject_00dd0e58*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dd0e58* b = static_cast<hkReferencedObject_00dd0e58*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dd0e58> struct hkArray_00dd0e58 { T_00dd0e58* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dd0e58() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dd0e58(hkFinishLoadedObjectFlag_00dd0e58) {}
  ~hkArray_00dd0e58() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dd0e58), 24); }
  T_00dd0e58& operator[](int i) { return m_data[i]; } const T_00dd0e58& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dd0e58* begin() { return m_data; }
  void pushBack(const T_00dd0e58& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dd0e58)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dd0e58 { V4 q; void sn(const hkV_00dd0e58& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct Tf_00dd0e58 { hkV_00dd0e58 c0, c1, c2, c3; Tf_00dd0e58() {} hkV_00dd0e58& col(int i) { return (&c0)[i]; } const hkV_00dd0e58& col(int i) const { return (&c0)[i]; } Tf_00dd0e58(const Tf_00dd0e58& o) { hkV_00dd0e58* d = &c0; const hkV_00dd0e58* s = &o.c0; hkV_00dd0e58 x = s[0], y = s[1], z = s[2], w = s[3]; d[0] = x; d[1] = y; d[2] = z; d[3] = w; } void mul(const Tf_00dd0e58& a, const Tf_00dd0e58& b) __asm__("fn_00c89860"); }; struct Sh_00dd0e58 { u32 z[3]; int m_12; u32 y; const Sh_00dd0e58* m_20; u32 x[6]; Tf_00dd0e58 m_48; }; struct Cd_00dd0e58 { const Sh_00dd0e58* m_0; u32 m_4; const Tf_00dd0e58* m_8; const Cd_00dd0e58* m_12; Cd_00dd0e58(const Cd_00dd0e58* p, const Tf_00dd0e58* t) { m_12 = p; m_8 = t; } void ss(const Sh_00dd0e58* s, u32 k) { m_0 = s; m_4 = k; } }; struct In_00dd0e58; struct Mg_00dd0e58; typedef void* (*Fp)(const Cd_00dd0e58& a, const Cd_00dd0e58& b, const In_00dd0e58& i, Mg_00dd0e58* m); struct Fe_00dd0e58 { Fp f[5]; const Fp& operator[](int i) const { return f[i]; } Fp g(int i) const { return f[i]; } }; struct Di_00dd0e58 { Fp g1(int a, int b) const { return m_2464[m_1440[a][b]].f[0]; } Fp g0(int a, int b) const { return m_2464[m_416[a][b]].f[0]; } const Fe_00dd0e58* gp(int a, int b) const { return &m_2464[m_416[a][b]]; } u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe_00dd0e58 m_2464[4]; const Fe_00dd0e58& ge(int a, int b) const { return m_2464[m_416[a][b]]; } }; struct Mg_00dd0e58; struct In_00dd0e58 { const Di_00dd0e58* m_0; u32 z[19]; u32 m_80; void* cr(const Cd_00dd0e58& a, const Cd_00dd0e58& b, Mg_00dd0e58* m) const; }; static inline void* c2(const Cd_00dd0e58* a, const Cd_00dd0e58* b, const In_00dd0e58* i, Mg_00dd0e58* m) { const int x = a->m_0->m_12; const int y = b->m_0->m_12; const Di_00dd0e58* d = i->m_0; int t; if (i->m_80) t = d->m_1440[x][y]; else t = d->m_416[x][y]; return d->m_2464[t].f[0](*a, *b, *i, m); } struct Sw_00dd0e58 { hkV_00dd0e58 c[5]; }; struct Ms_00dd0e58 { Tf_00dd0e58 t; Sw_00dd0e58 s; hkV_00dd0e58 m_144; float m_160, m_164, m_168; u8 a, b, c; }; struct Ca_00dd0e58 : hkReferencedObject_00dd0e58 { Mg_00dd0e58* m_8; Ca_00dd0e58(Mg_00dd0e58* m) : m_8(m) {} virtual void b0(); }; struct Ta_00dd0e58 : Ca_00dd0e58 { void* m_12; Ta_00dd0e58(Mg_00dd0e58* m) : Ca_00dd0e58(m) {} Ta_00dd0e58(void* c, Mg_00dd0e58* m) : Ca_00dd0e58(m) { m_12 = c; } virtual void b0(); void* operator new(__SIZE_TYPE__ n) { Ta_00dd0e58* b = (Ta_00dd0e58*)TM->allocateChunk(n, 32); b->m_memSizeAndFlags = n; return b; } void operator delete(void*) {} };
void* f_00dd0e58(const Cd_00dd0e58& a, const Cd_00dd0e58& b, const In_00dd0e58& i, Mg_00dd0e58* m) { Ta_00dd0e58* r = new Ta_00dd0e58(m); const Sh_00dd0e58* s = a.m_0; const Sh_00dd0e58* k = s->m_20; Ms_00dd0e58 ms = *(const Ms_00dd0e58*)a.m_8; ms.t.mul(*a.m_8, s->m_48); Cd_00dd0e58 n(&a, &ms.t); n.ss(k, 0); r->m_12 = c2(&n, &b, &i, m); return r; }
// as ._Z10f_00dd0e58RK11Cd_00dd0e58S1_RK11In_00dd0e58P11Mg_00dd0e58 00dd0e58
