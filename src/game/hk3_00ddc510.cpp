// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00ddc510 { char m_bool; hkBool_00ddc510() {} hkBool_00ddc510(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00ddc510 { int m_finishing; };
struct hkThreadMemory_00ddc510 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00ddc510* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00ddc510 {  virtual ~hkBaseObject_00ddc510() {} virtual void __first_virtual(); };
struct hkReferencedObject_00ddc510 : hkBaseObject_00ddc510 {
    s16 m_memSizeAndFlags; mutable s16 m_referenceCount;
    hkReferencedObject_00ddc510() : m_referenceCount(1) {} 
    hkReferencedObject_00ddc510(hkFinishLoadedObjectFlag_00ddc510) {}
    virtual ~hkReferencedObject_00ddc510() { m_referenceCount = 0; }
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00ddc510* b = static_cast<hkReferencedObject_00ddc510*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00ddc510* b = static_cast<hkReferencedObject_00ddc510*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00ddc510> struct hkArray_00ddc510 { T_00ddc510* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00ddc510() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00ddc510(hkFinishLoadedObjectFlag_00ddc510) {}
  ~hkArray_00ddc510() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00ddc510), 24); }
  T_00ddc510& operator[](int i) { return m_data[i]; } const T_00ddc510& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00ddc510* begin() { return m_data; }
  void pushBack(const T_00ddc510& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00ddc510)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00ddc510 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 z4() { const V4 z = {0,0,0,0}; return z; } struct CV_00ddc510 { hkV_00ddc510 m; }; struct Sh_00ddc510 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void o8(); virtual void o9(); virtual void o10(); virtual void o11(); virtual void o12(); virtual void o13(); virtual void o14(); virtual void sv(const hkV_00ddc510& d, CV_00ddc510& o) const; }; struct Mp_00ddc510 { u32 z[4]; const void* v; }; struct MsB_00ddc510 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual const Sh_00ddc510* cs(u32 k, char* b) const; }; struct Mz_00ddc510 { virtual void a0(); u32 z[3]; }; struct Ms_00ddc510 : Mz_00ddc510, MsB_00ddc510 { }; struct CP_00ddc510 { u32 z[8]; const Ms_00ddc510* m_32; const u32* m_36; int m_40; void sv(const hkV_00ddc510& d, CV_00ddc510& o) const; };
union Uq_00ddc510 { V4 q; u32 w[4]; }; static inline int gw(const hkV_00ddc510& v) { Uq_00ddc510 t; t.q = v.q; return (int)(t.w[3] & 0xc0ffffff) / 16; } static inline void sw(hkV_00ddc510& v, int k) { Uq_00ddc510 t; t.q = v.q; t.w[3] = k | 0x3f000000; v.q = t.q; } static inline float dt(const hkV_00ddc510& a, const hkV_00ddc510& b) { V4 m = vec_madd(a.q, b.q, z4()); V4 s = vec_add(m, vec_sld(m, m, 8)); union { V4 q; float f[4]; } u; u.q = vec_add(s, vec_sld(m, m, 4)); return u.f[0]; }
void CP_00ddc510::sv(const hkV_00ddc510& d, CV_00ddc510& o) const { float best = -3.40282e+38f; int k = 0; for (int i = 0; i < m_40; i++) { char b[256] __attribute__((aligned(16))); CV_00ddc510 c; const Sh_00ddc510* s = m_32->cs(m_36[i], b); s->sv(d, c); const float p = dt(c.m, d); if (best < p) { best = p; o.m = c.m; k = i * 3 + gw(c.m); } } sw(o.m, k); }
// as ._ZNK11CP_00ddc5102svERK12hkV_00ddc510R11CV_00ddc510 00ddc510
