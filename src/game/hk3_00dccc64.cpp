// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dccc64_00dccc64 { char m_bool; hkBool_00dccc64_00dccc64() {} hkBool_00dccc64_00dccc64(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dccc64_00dccc64 { int m_finishing; };
struct hkThreadMemory_00dccc64_00dccc64 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dccc64_00dccc64* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dccc64_00dccc64 { hkBaseObject_00dccc64_00dccc64() { }  hkBaseObject_00dccc64_00dccc64(int) {} virtual ~hkBaseObject_00dccc64_00dccc64() ; virtual void __first_virtual(); };
struct hkReferencedObject_00dccc64_00dccc64 : hkBaseObject_00dccc64_00dccc64 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00dccc64_00dccc64() { m_referenceCount = 1; } hkReferencedObject_00dccc64_00dccc64(const hkReferencedObject_00dccc64_00dccc64&) { m_referenceCount = 1; }
    hkReferencedObject_00dccc64_00dccc64(hkFinishLoadedObjectFlag_00dccc64_00dccc64) {}
    virtual ~hkReferencedObject_00dccc64_00dccc64() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dccc64_00dccc64* b = static_cast<hkReferencedObject_00dccc64_00dccc64*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dccc64_00dccc64* b = static_cast<hkReferencedObject_00dccc64_00dccc64*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dccc64_00dccc64> struct hkArray_00dccc64_00dccc64 { T_00dccc64_00dccc64* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dccc64_00dccc64() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dccc64_00dccc64(hkFinishLoadedObjectFlag_00dccc64_00dccc64) {}
  ~hkArray_00dccc64_00dccc64() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dccc64_00dccc64), 24); }
  T_00dccc64_00dccc64& operator[](int i) { return m_data[i]; } const T_00dccc64_00dccc64& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dccc64_00dccc64* begin() { return m_data; }
  void pushBack(const T_00dccc64_00dccc64& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dccc64_00dccc64)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dccc64_00dccc64 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00dccc64_00dccc64 { hkV_00dccc64_00dccc64 c[4]; void mul(const Tf_00dccc64_00dccc64& a, const Tf_00dccc64_00dccc64& b) __asm__("fn_00c89860"); }; struct Sh_00dccc64_00dccc64 { u32 z[3]; int m_12; const Sh_00dccc64_00dccc64* m_16; const Sh_00dccc64_00dccc64* m_20; u32 x[6]; Tf_00dccc64_00dccc64 m_48; }; struct Cd_00dccc64_00dccc64 { const Sh_00dccc64_00dccc64* m_0; u32 m_4; const Tf_00dccc64_00dccc64* m_8; const Cd_00dccc64_00dccc64* m_12; Cd_00dccc64_00dccc64(const Cd_00dccc64_00dccc64* p, const Tf_00dccc64_00dccc64* t) { m_12 = p; m_8 = t; } void ss(const Sh_00dccc64_00dccc64* s, u32 k) { m_0 = s; m_4 = k; } }; struct In_00dccc64_00dccc64; struct Mg_00dccc64_00dccc64; typedef void* (*Fp)(const Cd_00dccc64_00dccc64& a, const Cd_00dccc64_00dccc64& b, const In_00dccc64_00dccc64& i, Mg_00dccc64_00dccc64* m); struct Fe_00dccc64_00dccc64 { Fp f[5]; const Fp& operator[](int i) const { return f[i]; } Fp g(int i) const { return f[i]; } }; struct Di_00dccc64_00dccc64 { const Fe_00dccc64_00dccc64* gp(int a, int b) const { return &m_2464[m_416[a][b]]; } u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe_00dccc64_00dccc64 m_2464[4]; const Fe_00dccc64_00dccc64& ge(int a, int b) const { return m_2464[m_416[a][b]]; } }; struct Mg_00dccc64_00dccc64; struct In_00dccc64_00dccc64 { const Di_00dccc64_00dccc64* m_0; u32 z[19]; u32 m_80; void* cr(const Cd_00dccc64_00dccc64& a, const Cd_00dccc64_00dccc64& b, Mg_00dccc64_00dccc64* m) const; }; struct Ca_00dccc64_00dccc64 : hkReferencedObject_00dccc64_00dccc64 { Mg_00dccc64_00dccc64* m_8; Ca_00dccc64_00dccc64(Mg_00dccc64_00dccc64* m) : m_8(m) {} virtual void b0(); }; struct Bv_00dccc64_00dccc64 : Ca_00dccc64_00dccc64 { void* m_12; u32 m_16; Bv_00dccc64_00dccc64(const Cd_00dccc64_00dccc64& a, const Cd_00dccc64_00dccc64& b, const In_00dccc64_00dccc64& i, Mg_00dccc64_00dccc64* m) : Ca_00dccc64_00dccc64(m) { Cd_00dccc64_00dccc64 c(&a, a.m_8); c.ss(a.m_0->m_16, 0xffffffff); const Di_00dccc64_00dccc64& d = *i.m_0; const int y = b.m_0->m_12, x = c.m_0->m_12; const int t = i.m_80 ? d.m_1440[x][y] : d.m_416[x][y]; m_12 = d.m_2464[t].f[0](c, b, i, m); m_16 = 0; } virtual void b0(); void* operator new(__SIZE_TYPE__ n) { Bv_00dccc64_00dccc64* b = (Bv_00dccc64_00dccc64*)TM->allocateChunk(n, 32); b->m_memSizeAndFlags = n; return b; } void operator delete(void*) {} }; struct Bw_00dccc64_00dccc64 : Bv_00dccc64_00dccc64 { Bw_00dccc64_00dccc64(const Cd_00dccc64_00dccc64& a, const Cd_00dccc64_00dccc64& b, const In_00dccc64_00dccc64& i, Mg_00dccc64_00dccc64* m) : Bv_00dccc64_00dccc64(a, b, i, m) {  } virtual void b0(); }; struct Bx_00dccc64_00dccc64 : Bw_00dccc64_00dccc64 { Bx_00dccc64_00dccc64(const Cd_00dccc64_00dccc64& a, const Cd_00dccc64_00dccc64& b, const In_00dccc64_00dccc64& i, Mg_00dccc64_00dccc64* m) : Bw_00dccc64_00dccc64(a, b, i, m) {} virtual void b0(); };
void* f_00dccc64(const Cd_00dccc64_00dccc64& a, const Cd_00dccc64_00dccc64& b, const In_00dccc64_00dccc64& i, Mg_00dccc64_00dccc64* m) { return new Bv_00dccc64_00dccc64(a, b, i, m); }
// as ._Z10f_00dccc64RK20Cd_00dccc64_00dccc64S1_RK20In_00dccc64_00dccc64P20Mg_00dccc64_00dccc64 00dccc64
