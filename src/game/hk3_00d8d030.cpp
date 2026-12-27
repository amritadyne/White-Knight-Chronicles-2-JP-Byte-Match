// flags: -O3 -fno-strict-aliasing -fno-exceptions
extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool_00d8d030 { char m_bool; hkBool_00d8d030() {} hkBool_00d8d030(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct hkFinishLoadedObjectFlag_00d8d030 { int m_finishing; };
struct hkThreadMemory_00d8d030 { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); void freeStack(void* p) __asm__("fn_00c90708"); };
extern __thread hkThreadMemory_00d8d030* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkBaseObject_00d8d030 { hkBaseObject_00d8d030() {} virtual ~hkBaseObject_00d8d030() ; virtual void __first_virtual(); };
struct hkReferencedObject_00d8d030 : hkBaseObject_00d8d030 {
    u16 m_memSizeAndFlags; u16 m_referenceCount;
    hkReferencedObject_00d8d030() : m_referenceCount(1) {} 
    hkReferencedObject_00d8d030(hkFinishLoadedObjectFlag_00d8d030) {}
    virtual ~hkReferencedObject_00d8d030() {}
    virtual void calcContentStatistics(void* collector, const void* cls) const;
    void* operator new(__SIZE_TYPE__ n) { hkReferencedObject_00d8d030* b = static_cast<hkReferencedObject_00d8d030*>(TM->allocateChunk(n, 27)); b->m_memSizeAndFlags = (u16)n; return b; }
    void* operator new(__SIZE_TYPE__, void* p) { return p; }
    void operator delete(void* p) { hkReferencedObject_00d8d030* b = static_cast<hkReferencedObject_00d8d030*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, 27); }
    void addReference() const __asm__("fn_00c91ca4"); void removeReference() const __asm__("fn_00c922e8");
};
extern "C" void fn_00c86620(void* a, int n);
template <class T_00d8d030> struct hkArray_00d8d030 { T_00d8d030* m_data; int m_size; int m_capacityAndFlags;
  hkArray_00d8d030() : m_data(0), m_size(0), m_capacityAndFlags(0x80000000) {}
  hkArray_00d8d030(hkFinishLoadedObjectFlag_00d8d030) {}
  ~hkArray_00d8d030() { if ((m_capacityAndFlags & 0x80000000) == 0) TM->deallocateChunk(m_data, (m_capacityAndFlags & 0x3fffffff) * sizeof(T_00d8d030), 24); }
  T_00d8d030& operator[](int i) { return m_data[i]; } const T_00d8d030& operator[](int i) const { return m_data[i]; }
  int getSize() const { return m_size; } T_00d8d030* begin() { return m_data; }
  void pushBack(const T_00d8d030& t) { if (m_size == (m_capacityAndFlags & 0x3fffffff)) fn_00c86620(this, sizeof(T_00d8d030)); m_data[m_size] = t; m_size++; }
  void removeAt(int i) { m_size--; m_data[i] = m_data[m_size]; }
};
struct hkV_00d8d030 { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
struct Tf_00d8d030 { hkV_00d8d030 c[4]; }; struct Aa_00d8d030 { hkV_00d8d030 a, b; }; struct Sh_00d8d030 { virtual void o0(); virtual void o1(); virtual void o2(); virtual void o3(); virtual void o4(); virtual void o5(); virtual void o6(); virtual void o7(); virtual void x(const Tf_00d8d030& t, float r, Aa_00d8d030& o) const; }; struct TS_00d8d030 { u32 z[6]; const Sh_00d8d030* m_24; u32 y; hkV_00d8d030 m_32; void g(const Tf_00d8d030& t, float r, Aa_00d8d030& o) const; }; static inline void rt(hkV_00d8d030& d, const Tf_00d8d030& t, const hkV_00d8d030& v) { const V4 z = {0,0,0,0}; V4 a = vec_madd(vec_splat(v.q, 0), t.c[0].q, z); a = vec_madd(vec_splat(v.q, 1), t.c[1].q, a); d.q = vec_madd(vec_splat(v.q, 2), t.c[2].q, a); }
void TS_00d8d030::g(const Tf_00d8d030& t, float r, Aa_00d8d030& o) const { const hkV_00d8d030& v = m_32; const Sh_00d8d030* s = m_24; s->x((const Tf_00d8d030&)t.c, r, (Aa_00d8d030&)o.a); hkV_00d8d030 d; rt(d, *(const Tf_00d8d030*)t.c, v); hkV_00d8d030& a = o.a; a.q = vec_add(a.q, d.q); hkV_00d8d030& b = o.b; b.q = vec_add(b.q, d.q); }
// as ._ZNK11TS_00d8d0301gERK11Tf_00d8d030fR11Aa_00d8d030 00d8d030
