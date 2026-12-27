// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00da56d8 { char m_bool; hkBool_00da56d8() {} hkBool_00da56d8(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00da56d8 { int m_finishing; };
struct hkThreadMemory_00da56d8 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00da56d8* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00da56d8 {  virtual ~hkBaseObject_00da56d8() {} virtual void __first_virtual(); };
struct hkReferencedObject_00da56d8 : hkBaseObject_00da56d8 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00da56d8() { m_referenceCount = 1; } 
    hkReferencedObject_00da56d8(hkFinishLoadedObjectFlag_00da56d8) {}
    virtual ~hkReferencedObject_00da56d8() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00da56d8* b = static_cast<hkReferencedObject_00da56d8*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00da56d8* b = static_cast<hkReferencedObject_00da56d8*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00da56d8> struct hkArray_00da56d8 { T_00da56d8* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00da56d8() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00da56d8(hkFinishLoadedObjectFlag_00da56d8) {}
  ~hkArray_00da56d8() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00da56d8), 24); }
  T_00da56d8& operator[](int i) { return m_data[i]; } const T_00da56d8& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00da56d8* begin() { return m_data; }
  void pushBack(const T_00da56d8& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00da56d8)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00da56d8 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00da56d8 { hkV_00da56d8 c[4]; void mul(const Tf_00da56d8& a, const Tf_00da56d8& b) __asm__("fn_00c89860"); }; struct Sh_00da56d8 { u32 z[3]; int m_12; u32 y; const Sh_00da56d8* m_20; u32 x[6]; Tf_00da56d8 m_48; }; struct Cd_00da56d8 { const Sh_00da56d8* m_0; u32 m_4; const Tf_00da56d8* m_8; const Cd_00da56d8* m_12; Cd_00da56d8(const Cd_00da56d8* p, const Tf_00da56d8* t) { m_12 = p; m_8 = t; } void ss(const Sh_00da56d8* s, u32 k) { m_0 = s; m_4 = k; } }; struct In_00da56d8; struct Mg_00da56d8; typedef void* (*Fp)(const Cd_00da56d8& a, const Cd_00da56d8& b, const In_00da56d8& i, Mg_00da56d8* m); struct Fe_00da56d8 { Fp f[5]; const Fp& operator[](int i) const { return f[i]; } Fp g(int i) const { return f[i]; } }; struct Di_00da56d8 { const Fe_00da56d8* gp(int a, int b) const { return &m_2464[m_416[a][b]]; } u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe_00da56d8 m_2464[4]; const Fe_00da56d8& ge(int a, int b) const { return m_2464[m_416[a][b]]; } }; struct Mg_00da56d8; struct In_00da56d8 { const Di_00da56d8* m_0; u32 z[19]; u32 m_80; void* cr(const Cd_00da56d8& a, const Cd_00da56d8& b, Mg_00da56d8* m) const; }; extern const V4 g_0120e230; extern const V4 g_0120e1d0; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, g_0120e1d0), h, r); return vec_sel(e, z, m); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } static inline V4 dt3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline float lq(V4 l_) { const V4 z = {0,0,0,0}; V4 l = dt3(l_, l_); return x0(vec_madd(isq(l), l, z)); } static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } struct Ab_00da56d8 { hkV_00da56d8 m_0, m_16; void se() { m_16.q = spl(3.40282e+38f); m_0.q = spl(3.40282e+38f); } }; struct Ar_00da56d8 { u32 d; int n; int c; Ar_00da56d8() : d(0), n(0), c(0x80000000) {} }; struct Ca_00da56d8 : hkReferencedObject_00da56d8 { Mg_00da56d8* m_8; Ca_00da56d8(Mg_00da56d8* m) : m_8(m) {} virtual void b0(); }; struct Bv_00da56d8 : Ca_00da56d8 { Ar_00da56d8 m_12; hkV_00da56d8 m_32 __attribute__((aligned(16))); hkV_00da56d8 m_48; Bv_00da56d8(Mg_00da56d8* m) : Ca_00da56d8(m) { m_48.q = spl(3.40282e+38f); m_32.q = spl(3.40282e+38f); } virtual void b0(); void* operator new(__SIZE_TYPE__ n) { Bv_00da56d8* b = (Bv_00da56d8*)TM->allocateChunk(n, 32); b->m_memSizeAndFlags = n; return b; } void operator delete(void*) {} }; struct Bx_00da56d8 : Bv_00da56d8 { Bx_00da56d8(Mg_00da56d8* m) : Bv_00da56d8(m) {} virtual void b0(); }; struct Bw_00da56d8 : Bx_00da56d8 { Bw_00da56d8(Mg_00da56d8* m) : Bx_00da56d8(m) {} virtual void b0(); }; struct Sq_00da56d8 { u32 z[40]; float m_160; };
void* f_00da56d8(const Cd_00da56d8& a, const Cd_00da56d8& b, const In_00da56d8& i, Mg_00da56d8* m) { if (((const Sq_00da56d8*)a.m_8)->m_160 < ((const Sq_00da56d8*)b.m_8)->m_160) return new Bv_00da56d8(m); return new Bw_00da56d8(m); }
// as ._Z10f_00da56d8RK11Cd_00da56d8S1_RK11In_00da56d8P11Mg_00da56d8 00da56d8
