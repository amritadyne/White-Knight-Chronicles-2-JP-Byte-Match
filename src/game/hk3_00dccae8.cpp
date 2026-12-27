// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dccae8 { char m_bool; hkBool_00dccae8() {} hkBool_00dccae8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dccae8 { int m_finishing; };
struct hkThreadMemory_00dccae8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dccae8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dccae8 { hkBaseObject_00dccae8() { }  hkBaseObject_00dccae8(int) {} virtual ~hkBaseObject_00dccae8() ; virtual void __first_virtual(); };
struct hkReferencedObject_00dccae8 : hkBaseObject_00dccae8 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00dccae8() { m_referenceCount = 1; } hkReferencedObject_00dccae8(const hkReferencedObject_00dccae8&) { m_referenceCount = 1; }
    hkReferencedObject_00dccae8(hkFinishLoadedObjectFlag_00dccae8) {}
    virtual ~hkReferencedObject_00dccae8() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dccae8* b = static_cast<hkReferencedObject_00dccae8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dccae8* b = static_cast<hkReferencedObject_00dccae8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dccae8> struct hkArray_00dccae8 { T_00dccae8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dccae8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dccae8(hkFinishLoadedObjectFlag_00dccae8) {}
  ~hkArray_00dccae8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dccae8), 24); }
  T_00dccae8& operator[](int i) { return m_data[i]; } const T_00dccae8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dccae8* begin() { return m_data; }
  void pushBack(const T_00dccae8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dccae8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dccae8 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00dccae8 { hkV_00dccae8 c[4]; void mul(const Tf_00dccae8& a, const Tf_00dccae8& b) __asm__("fn_00c89860"); }; struct Sh_00dccae8 { u32 z[3]; int m_12; const Sh_00dccae8* m_16; const Sh_00dccae8* m_20; u32 x[6]; Tf_00dccae8 m_48; }; struct Cd_00dccae8 { const Sh_00dccae8* m_0; u32 m_4; const Tf_00dccae8* m_8; const Cd_00dccae8* m_12; Cd_00dccae8(const Cd_00dccae8* p, const Tf_00dccae8* t) { m_12 = p; m_8 = t; } void ss(const Sh_00dccae8* s, u32 k) { m_0 = s; m_4 = k; } }; struct In_00dccae8; struct Mg_00dccae8; typedef void* (*Fp)(const Cd_00dccae8& a, const Cd_00dccae8& b, const In_00dccae8& i, Mg_00dccae8* m); struct Fe_00dccae8 { Fp f[5]; const Fp& operator[](int i) const { return f[i]; } Fp g(int i) const { return f[i]; } }; struct Di_00dccae8 { const Fe_00dccae8* gp(int a, int b) const { return &m_2464[m_416[a][b]]; } u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe_00dccae8 m_2464[4]; const Fe_00dccae8& ge(int a, int b) const { return m_2464[m_416[a][b]]; } }; struct Mg_00dccae8; struct In_00dccae8 { const Di_00dccae8* m_0; u32 z[19]; u32 m_80; void* cr(const Cd_00dccae8& a, const Cd_00dccae8& b, Mg_00dccae8* m) const; }; struct Ca_00dccae8 : hkReferencedObject_00dccae8 { Mg_00dccae8* m_8; Ca_00dccae8(Mg_00dccae8* m) : m_8(m) {} virtual void b0(); }; struct Bv_00dccae8 : Ca_00dccae8 { void* m_12; u32 m_16; Bv_00dccae8(const Cd_00dccae8& a, const Cd_00dccae8& b, const In_00dccae8& i, Mg_00dccae8* m) : Ca_00dccae8(m) { Cd_00dccae8 c(&b, b.m_8); c.ss(b.m_0->m_16, 0xffffffff); const Di_00dccae8& d = *i.m_0; const int y = a.m_0->m_12, x = c.m_0->m_12; const int t = i.m_80 ? d.m_1440[x][y] : d.m_416[x][y]; m_12 = d.m_2464[t].f[0](c, a, i, m); m_16 = 0; } virtual void b0(); void* operator new(__SIZE_TYPE__ n) { Bv_00dccae8* b = (Bv_00dccae8*)TM->allocateChunk(n, 32); b->m_memSizeAndFlags = n; return b; } void operator delete(void*) {} }; struct Bw_00dccae8 : Bv_00dccae8 { Bw_00dccae8(const Cd_00dccae8& a, const Cd_00dccae8& b, const In_00dccae8& i, Mg_00dccae8* m) : Bv_00dccae8(a, b, i, m) {  } virtual void b0(); }; struct Bx_00dccae8 : Bw_00dccae8 { Bx_00dccae8(const Cd_00dccae8& a, const Cd_00dccae8& b, const In_00dccae8& i, Mg_00dccae8* m) : Bw_00dccae8(a, b, i, m) {} virtual void b0(); };
void* f_00dccae8(const Cd_00dccae8& a, const Cd_00dccae8& b, const In_00dccae8& i, Mg_00dccae8* m) { return new Bx_00dccae8(a, b, i, m); }
// as ._Z10f_00dccae8RK11Cd_00dccae8S1_RK11In_00dccae8P11Mg_00dccae8 00dccae8
