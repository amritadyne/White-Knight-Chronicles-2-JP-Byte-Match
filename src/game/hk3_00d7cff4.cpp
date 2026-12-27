// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d7cff4 { char m_bool; hkBool_00d7cff4() {} hkBool_00d7cff4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d7cff4 { int m_finishing; };
struct hkThreadMemory_00d7cff4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d7cff4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d7cff4 { hkBaseObject_00d7cff4() {} virtual ~hkBaseObject_00d7cff4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d7cff4 : hkBaseObject_00d7cff4 {
    u16 m_memSizeAndFlags; s16 m_referenceCount;
    hkReferencedObject_00d7cff4() : m_referenceCount(1) {} 
    hkReferencedObject_00d7cff4(hkFinishLoadedObjectFlag_00d7cff4) {}
    virtual ~hkReferencedObject_00d7cff4() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d7cff4* b = static_cast<hkReferencedObject_00d7cff4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d7cff4* b = static_cast<hkReferencedObject_00d7cff4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d7cff4> struct hkArray_00d7cff4 { T_00d7cff4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d7cff4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d7cff4(hkFinishLoadedObjectFlag_00d7cff4) {}
  ~hkArray_00d7cff4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d7cff4), 24); }
  T_00d7cff4& operator[](int i) { return m_data[i]; } const T_00d7cff4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d7cff4* begin() { return m_data; }
  void pushBack(const T_00d7cff4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d7cff4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d7cff4 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00d7cff4 { hkV_00d7cff4 c[4]; void mul(const Tf_00d7cff4& a, const Tf_00d7cff4& b) __asm__("fn_00c89860"); }; struct Sh_00d7cff4 { u32 z[3]; int m_12; u32 y; const Sh_00d7cff4* m_20; u32 x[6]; Tf_00d7cff4 m_48; }; struct Cd_00d7cff4 { const Sh_00d7cff4* m_0; u32 m_4; const Tf_00d7cff4* m_8; const Cd_00d7cff4* m_12; Cd_00d7cff4(const Cd_00d7cff4* p, const Tf_00d7cff4* t) { m_12 = p; m_8 = t; } void ss(const Sh_00d7cff4* s, u32 k) { m_0 = s; m_4 = k; } }; struct In_00d7cff4; struct Mg_00d7cff4; typedef void* (*Fp)(const Cd_00d7cff4& a, const Cd_00d7cff4& b, const In_00d7cff4& i, Mg_00d7cff4* m); struct Fe_00d7cff4 { Fp f[5]; const Fp& operator[](int i) const { return f[i]; } Fp g(int i) const { return f[i]; } }; struct Di_00d7cff4 { const Fe_00d7cff4* gp(int a, int b) const { return &m_2464[m_416[a][b]]; } u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe_00d7cff4 m_2464[4]; const Fe_00d7cff4& ge(int a, int b) const { return m_2464[m_416[a][b]]; } }; struct Mg_00d7cff4; struct In_00d7cff4 { const Di_00d7cff4* m_0; u32 z[19]; u32 m_80; void* cr(const Cd_00d7cff4& a, const Cd_00d7cff4& b, Mg_00d7cff4* m) const; }; inline void* In_00d7cff4::cr(const Cd_00d7cff4& a, const Cd_00d7cff4& b, Mg_00d7cff4* m) const { const Di_00d7cff4* d = m_0; const int x = a.m_0->m_12; const int y = b.m_0->m_12; int t; if (m_80) t = d->m_1440[x][y]; else t = d->m_416[x][y]; return d->m_2464[t].f[0](a, b, *this, m); } struct Pr_00d7cff4 { const Cd_00d7cff4* m_0; u32 z[3]; const Cd_00d7cff4* m_16; u32 y[7]; const In_00d7cff4* m_48; u32 x[3]; Mg_00d7cff4* m_64; }; struct En_00d7cff4 { u8 f : 4; u8 g : 1; u8 h : 3; u8 m_1, m_2; };
void** f_00d7cff4(const Pr_00d7cff4& p, En_00d7cff4* e, void** o) { e->f = 0; e->h = 6; o[0] = p.m_48->cr(*p.m_0, *p.m_16, p.m_64); e->m_2 = 0xff; o += 4; return o; }
// as ._Z10f_00d7cff4RK11Pr_00d7cff4P11En_00d7cff4PPv 00d7cff4
