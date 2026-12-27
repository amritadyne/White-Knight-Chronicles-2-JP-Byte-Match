// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d73568 { char m_bool; hkBool_00d73568() {} hkBool_00d73568(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d73568 { int m_finishing; };
struct hkThreadMemory_00d73568 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d73568* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d73568 {  virtual ~hkBaseObject_00d73568() {} virtual void __first_virtual(); };
struct hkReferencedObject_00d73568 : hkBaseObject_00d73568 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d73568() { m_referenceCount = 1; } 
    hkReferencedObject_00d73568(hkFinishLoadedObjectFlag_00d73568) {}
    virtual ~hkReferencedObject_00d73568() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d73568* b = static_cast<hkReferencedObject_00d73568*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d73568* b = static_cast<hkReferencedObject_00d73568*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d73568> struct hkArray_00d73568 { T_00d73568* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d73568() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d73568(hkFinishLoadedObjectFlag_00d73568) {}
  ~hkArray_00d73568() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d73568), 24); }
  T_00d73568& operator[](int i) { return m_data[i]; } const T_00d73568& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d73568* begin() { return m_data; }
  void pushBack(const T_00d73568& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d73568)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d73568 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }
static inline V4 d3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); return vec_add(vec_add(m, vec_sld(m, m, 8)), vec_sld(m, m, 4)); }union UF_00d73568 { V4 q; float f[4]; }; static inline float g0(V4 a) { UF_00d73568 o; o.q = a; return o.f[0]; } extern const V4 g_0120e1d0;
static inline __attribute__((always_inline)) float fw_f(const hkV_00d73568& p, const hkV_00d73568& a, const hkV_00d73568& b, hkV_00d73568& w, float* tp)  { V4 d = vec_sub(b.q, a.q); V4 e = vec_sub(a.q, p.q); const V4 z = {0,0,0,0}; V4 l = d3(d, d); V4 k = d3(d, e); V4 i = vec_re(l); i = vec_madd(vec_nmsub(i, l, g_0120e1d0), i, i); UF_00d73568 r; r.q = vec_madd(vec_sub(z, k), i, z); float t = r.f[0]; if (t < 0.0f) t = 0.0f; else if (t > 1.0f) t = 1.0f; V4 x = vec_madd(d, spl(t), e); w.q = vec_madd(x, spl(-1.0f), z); if (tp) *tp = t; return g0(d3(x, x)); }
float f_00d73568(const hkV_00d73568& p, const hkV_00d73568& a, const hkV_00d73568& b, hkV_00d73568& w, float* tp) { return fw_f(p, a, b, w, tp); }
// as ._Z10f_00d73568RK12hkV_00d73568S1_S1_RS_Pf 00d73568
