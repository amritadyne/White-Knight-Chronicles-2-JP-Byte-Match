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
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag { int m_finishing; };
struct hkThreadMemory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject {  virtual ~hkBaseObject() {} virtual void __first_virtual(); };
struct hkReferencedObject : hkBaseObject {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject() { m_referenceCount = 1; } 
    hkReferencedObject(hkFinishLoadedObjectFlag) {}
    virtual ~hkReferencedObject() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T> struct hkArray { T* m_data; int m_size; int m_capacityAndFlags;
  hkArray() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray(hkFinishLoadedObjectFlag) {}
  ~hkArray() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T), 24); }
  T& operator[](int i) { return m_data[i]; } const T& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T* begin() { return m_data; }
  void pushBack(const T& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV { V4 q; void sn(const hkV& v) { const V4 z = {0,0,0,0}; q = vec_sub(z, v.q); } }; struct Tf { hkV c0, c1, c2, c3; Tf() {} hkV& col(int i) { return (&c0)[i]; } const hkV& col(int i) const { return (&c0)[i]; } Tf(const Tf& o) { hkV* d = &c0; const hkV* s = &o.c0; hkV x = s[0], y = s[1], z = s[2], w = s[3]; d[0] = x; d[1] = y; d[2] = z; d[3] = w; } void mul(const Tf& a, const Tf& b) __asm__("fn_00c89860"); }; struct Sh { u32 z[3]; int m_12; u32 y; const Sh* m_20; u32 x[6]; Tf m_48; }; struct Cd { const Sh* m_0; u32 m_4; const Tf* m_8; const Cd* m_12; Cd(const Cd* p, const Tf* t) { m_12 = p; m_8 = t; } void ss(const Sh* s, u32 k) { m_0 = s; m_4 = k; } }; struct In; struct Mg; typedef void* (*Fp)(const Cd& a, const Cd& b, const In& i, Mg* m); struct Fe { Fp f[5]; const Fp& operator[](int i) const { return f[i]; } Fp g(int i) const { return f[i]; } }; struct Di { Fp g1(int a, int b) const { return m_2464[m_1440[a][b]].f[0]; } Fp g0(int a, int b) const { return m_2464[m_416[a][b]].f[0]; } const Fe* gp(int a, int b) const { return &m_2464[m_416[a][b]]; } u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe m_2464[4]; const Fe& ge(int a, int b) const { return m_2464[m_416[a][b]]; } }; struct Mg; struct In { const Di* m_0; u32 z[19]; u32 m_80; void* cr(const Cd& a, const Cd& b, Mg* m) const; }; static inline void* c2(const Cd* a, const Cd* b, const In* i, Mg* m) { const int x = a->m_0->m_12; const int y = b->m_0->m_12; const Di* d = i->m_0; int t; if (i->m_80) t = d->m_1440[x][y]; else t = d->m_416[x][y]; return d->m_2464[t].f[0](*a, *b, *i, m); } struct Sw { hkV c[5]; }; struct Ms { Tf t; Sw s; hkV m_144; float m_160, m_164, m_168; u8 a, b, c; }; struct Ca : hkReferencedObject { Mg* m_8; Ca(Mg* m) : m_8(m) {} virtual void b0(); }; struct Ta : Ca { void* m_12; Ta(const Cd& a, const Cd& b, const In& i, Mg* m) : Ca(m) { const Sh* s = a.m_0; const Sh* k = s->m_20; Ms ms = *(const Ms*)a.m_8; ms.t.mul(*a.m_8, s->m_48); Cd n(&a, &ms.t); n.ss(k, 0); m_12 = c2(&n, &b, &i, m); } virtual void b0(); void* operator new(__SIZE_TYPE__ n) { Ta* b = (Ta*)TM->allocateChunk(n, 32); b->m_memSizeAndFlags = n; return b; } void operator delete(void*) {} }; struct Tb : Ta { Tb(const Cd& a, const Cd& b, const In& i, Mg* m) : Ta(a, b, i, m) {} virtual void b0(); }; struct Tc : Tb { Tc(const Cd& a, const Cd& b, const In& i, Mg* m) : Tb(b, a, i, m) {} virtual void b0(); };
void* f(const Cd& a, const Cd& b, const In& i, Mg* m) { return new Tc(a, b, i, m); }
// as ._Z1fRK2CdS1_RK2InP2Mg 00dd1090
