// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00dc58a8 { char m_bool; hkBool_00dc58a8() {} hkBool_00dc58a8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00dc58a8 { int m_finishing; };
struct hkThreadMemory_00dc58a8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00dc58a8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00dc58a8 { hkBaseObject_00dc58a8() {} virtual ~hkBaseObject_00dc58a8() ; virtual void __first_virtual(); };
struct hkReferencedObject_00dc58a8 : hkBaseObject_00dc58a8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00dc58a8() : m_referenceCount(1) {} 
    hkReferencedObject_00dc58a8(hkFinishLoadedObjectFlag_00dc58a8) {}
    virtual ~hkReferencedObject_00dc58a8() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00dc58a8* b = static_cast<hkReferencedObject_00dc58a8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00dc58a8* b = static_cast<hkReferencedObject_00dc58a8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00dc58a8> struct hkArray_00dc58a8 { T_00dc58a8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00dc58a8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00dc58a8(hkFinishLoadedObjectFlag_00dc58a8) {}
  ~hkArray_00dc58a8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00dc58a8), 24); }
  T_00dc58a8& operator[](int i) { return m_data[i]; } const T_00dc58a8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00dc58a8* begin() { return m_data; }
  void pushBack(const T_00dc58a8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00dc58a8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00dc58a8 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00dc58a8 { hkV_00dc58a8 c[4]; void mul(const Tf_00dc58a8& a, const Tf_00dc58a8& b) __asm__("fn_00c89860"); }; struct Sh_00dc58a8 { u32 z[3]; int m_12; u32 y; const Sh_00dc58a8* m_20; u32 x[6]; Tf_00dc58a8 m_48; }; struct Cd_00dc58a8 { const Sh_00dc58a8* m_0; u32 m_4; const Tf_00dc58a8* m_8; const Cd_00dc58a8* m_12; Cd_00dc58a8(const Cd_00dc58a8* p, const Tf_00dc58a8* t) { m_12 = p; m_8 = t; } void ss(const Sh_00dc58a8* s, u32 k) { m_0 = s; m_4 = k; } }; struct In_00dc58a8; struct Mg_00dc58a8; typedef void* (*Fp)(const Cd_00dc58a8& a, const Cd_00dc58a8& b, const In_00dc58a8& i, Mg_00dc58a8* m); struct Fe_00dc58a8 { Fp f[5]; const Fp& operator[](int i) const { return f[i]; } Fp g(int i) const { return f[i]; } }; struct Di_00dc58a8 { const Fe_00dc58a8* gp(int a, int b) const { return &m_2464[m_416[a][b]]; } u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe_00dc58a8 m_2464[4]; const Fe_00dc58a8& ge(int a, int b) const { return m_2464[m_416[a][b]]; } }; struct Mg_00dc58a8; struct In_00dc58a8 { const Di_00dc58a8* m_0; u32 z[19]; u32 m_80; void* cr(const Cd_00dc58a8& a, const Cd_00dc58a8& b, Mg_00dc58a8* m) const; }; struct Tr_00dc58a8 { u16 v; Tr_00dc58a8() { v = 0xffff; } }; struct Ta_00dc58a8 { Tr_00dc58a8* d; int n; int c; Ta_00dc58a8() : d(0), n(0), c(0x80000000) {} int cp() const { return c & 0x3fffffff; } void rr(int k_, int s) __asm__("fn_00c86700"); static int mx(int a, int b) { return a > b ? a : b; } void rs(int k) { if (cp() < k) { int c2 = 2 * cp(); rr(k < c2 ? c2 : k, 2); } } void ss(int k) { const int o = n; if (k > o) { rs(k); Tr_00dc58a8* e = d + o; for (int i = 0; i < k - o; i++) new (e + i) Tr_00dc58a8; } n = k; } void sv(int k, u16 v) { const int o = n; if (k > o) { rs(k); for (int i = o; i < k; i++) d[i].v = v; } n = k; } }; struct Shv_00dc58a8 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual int nm() const; }; struct Ca_00dc58a8 : hkReferencedObject_00dc58a8 { Mg_00dc58a8* m_8; Ca_00dc58a8(Mg_00dc58a8* m) : m_8(m) {} virtual void b0(); }; struct Bv_00dc58a8 : Ca_00dc58a8 { Ta_00dc58a8 m_12; Bv_00dc58a8(const Cd_00dc58a8& a, Mg_00dc58a8* m) : Ca_00dc58a8(m) { if (m) { const int k = ((const Shv_00dc58a8*)a.m_0)->nm(); m_12.sv(k, 0xffff); } } virtual void b0(); void* operator new(__SIZE_TYPE__ n) { Bv_00dc58a8* b = (Bv_00dc58a8*)TM->allocateChunk(n, 32); b->m_memSizeAndFlags = n; return b; } void operator delete(void*) {} }; struct Bx_00dc58a8 : Bv_00dc58a8 { Bx_00dc58a8(const Cd_00dc58a8& a, Mg_00dc58a8* m) : Bv_00dc58a8(a, m) {} virtual void b0(); }; struct By_00dc58a8 : Bx_00dc58a8 { By_00dc58a8(const Cd_00dc58a8& a, Mg_00dc58a8* m) : Bx_00dc58a8(a, m) {} virtual void b0(); };
void* f_00dc58a8(const Cd_00dc58a8& a, const Cd_00dc58a8& b, const In_00dc58a8& i, Mg_00dc58a8* m) { return new By_00dc58a8(b, m); }
// as ._Z10f_00dc58a8RK11Cd_00dc58a8S1_RK11In_00dc58a8P11Mg_00dc58a8 00dc58a8
