// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00e57fd4 { char m_bool; hkBool_00e57fd4() {} hkBool_00e57fd4(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00e57fd4 { int m_finishing; };
struct hkThreadMemory_00e57fd4 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00e57fd4* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00e57fd4 { hkBaseObject_00e57fd4() {} virtual ~hkBaseObject_00e57fd4() {} virtual void __first_virtual(); };
struct hkReferencedObject_00e57fd4 : hkBaseObject_00e57fd4 {
    s16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00e57fd4() : m_referenceCount(1) {} 
    hkReferencedObject_00e57fd4(hkFinishLoadedObjectFlag_00e57fd4) {}
    virtual ~hkReferencedObject_00e57fd4() ;
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00e57fd4* b = static_cast<hkReferencedObject_00e57fd4*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00e57fd4* b = static_cast<hkReferencedObject_00e57fd4*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00e57fd4> struct hkArray_00e57fd4 { T_00e57fd4* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00e57fd4() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00e57fd4(hkFinishLoadedObjectFlag_00e57fd4) {}
  ~hkArray_00e57fd4() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00e57fd4), 24); }
  T_00e57fd4& operator[](int i) { return m_data[i]; } const T_00e57fd4& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00e57fd4* begin() { return m_data; }
  void pushBack(const T_00e57fd4& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e57fd4)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00e57fd4 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }
extern const V4 g_01220440; extern "C" int fn_00c8bfa4(float f); struct PC_00e57fd4 { u32 z[8]; hkArray_00e57fd4<hkV_00e57fd4> m_32; void g(float t, hkV_00e57fd4& o) const; }; static inline void ip(hkV_00e57fd4& o, const hkV_00e57fd4& a, const hkV_00e57fd4& b, float t) { const V4 z = {0,0,0,0}; V4 s = spl(t); o.q = vec_madd(s, b.q, vec_madd(vec_sub(g_01220440, s), a.q, z)); }
void PC_00e57fd4::g(float t, hkV_00e57fd4& o) const { int i = 0; float f = 0.0f; if (t < 0.0f) { i = 0; f = 0.0f; } else { i = fn_00c8bfa4(t); f = i; } const int j = i + 1; const hkArray_00e57fd4<hkV_00e57fd4>& a = m_32; if (j < a.getSize()) ip(o, a[i], a[j], t - f); else o = a[i]; }
// as ._ZNK11PC_00e57fd41gEfR12hkV_00e57fd4 00e57fd4
